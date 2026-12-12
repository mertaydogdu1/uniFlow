import logging

import pytest

from app.config import settings
from app.models.analysis import ExtractedItemRecord
from app.schemas.extraction import ItemStatus
from app.services.extraction import ExtractionError, build_document_text, extract_information
from app.services.llm import FakeLLMClient, LLMClient, LLMError, LLMResult, get_llm_client
from tests.conftest import make_pdf


class ScriptedLLMClient(LLMClient):
    """Testlerde önceden belirlenmiş bir JSON döndüren sahte istemci. Gerçek API çağrılmaz."""

    provider_name = "test"
    model = "test-model"

    def __init__(self, data: dict):
        self.data = data
        self.last_user_prompt = ""

    def _call(self, system_prompt, user_prompt, json_schema):
        self.last_user_prompt = user_prompt
        return LLMResult(self.data, self.provider_name, self.model, input_tokens=1200, output_tokens=300)


SAMPLE_OUTPUT = {
    "belge_turu": "burs",
    "program_adi": {
        "deger": "Örnek Vakfı 2027 Lisans Bursu",
        "kaynak_sayfa": 1,
        "kaynak_alinti": "Örnek Vakfı 2027 Lisans Bursu",
        "durum": "kesin",
    },
    "kosullar": [
        # Kaynağı olmayan "kesin" bilgi → şema bunu 'belirsiz'e düşürmeli.
        {"deger": "Not ortalaması en az 2,50", "kaynak_sayfa": None, "kaynak_alinti": None, "durum": "kesin"}
    ],
    "gerekli_belgeler": [],
    "son_tarihler": [
        {
            "deger": "15 Mart 2027",
            "kaynak_sayfa": 3,
            "kaynak_alinti": "15 Mart 2027 tarihinde sona erer",
            "durum": "celiskili",
            "tarih": "2027-03-15",
            "alternatifler": [
                {"deger": "20 Mart 2027", "kaynak_sayfa": 3, "kaynak_alinti": "son gün 20 Mart 2027'dir"}
            ],
        }
    ],
    "basvuru_adimlari": [
        {"deger": "Başvuru formunu doldur", "kaynak_sayfa": 2, "kaynak_alinti": "formu doldurulur", "durum": "kesin", "sira": 1}
    ],
}


# --- llm.py ---


def test_fake_client_returns_empty_valid_result():
    result = FakeLLMClient().generate_json("sistem", "kullanıcı", {})
    assert result.data == {"belge_turu": "bilinmiyor"}


def test_unknown_provider_gives_clear_error(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "olmayan-saglayici")
    with pytest.raises(LLMError):
        get_llm_client()


def test_token_usage_is_logged(caplog):
    with caplog.at_level(logging.INFO, logger="uniflow.llm"):
        ScriptedLLMClient(SAMPLE_OUTPUT).generate_json("s", "u", {})
    assert "girdi_token=1200" in caplog.text
    assert "çıktı_token=300" in caplog.text


# --- extraction.py ---


def test_document_text_is_labeled_with_page_numbers():
    text = build_document_text([(1, "birinci"), (2, "")])
    assert "=== SAYFA 1 ===\nbirinci" in text
    assert "=== SAYFA 2 ===\n(bu sayfada metin yok)" in text


def test_extract_information_validates_output():
    client = ScriptedLLMClient(SAMPLE_OUTPUT)
    result, llm_result = extract_information([(1, "metin")], client)

    assert "=== SAYFA 1 ===" in client.last_user_prompt
    assert result.kosullar[0].durum == ItemStatus.BELIRSIZ  # kaynaksız → kesin değil
    assert result.son_tarihler[0].durum == ItemStatus.CELISKILI
    assert result.son_tarihler[0].alternatifler[0].deger == "20 Mart 2027"
    assert llm_result.input_tokens == 1200


def test_invalid_model_output_raises_error():
    client = ScriptedLLMClient({"belge_turu": "burs", "kosullar": [{"deger": "x"}]})  # durum eksik
    with pytest.raises(ExtractionError):
        extract_information([(1, "metin")], client)


# --- API ---


def upload_sample(client) -> int:
    pdf = make_pdf(["Örnek Vakfı 2027 Lisans Bursu başvuru yönergesi ve koşulları."])
    return client.post("/api/documents", files={"file": ("y.pdf", pdf, "application/pdf")}).json()["id"]


def use_llm(scripted_client):
    from app.api.analyses import llm_client_dependency
    from app.main import app

    app.dependency_overrides[llm_client_dependency] = lambda: scripted_client


def test_analysis_endpoint_saves_items_and_tokens(client, session):
    document_id = upload_sample(client)
    use_llm(ScriptedLLMClient(SAMPLE_OUTPUT))

    response = client.post(f"/api/documents/{document_id}/analyses")
    assert response.status_code == 201
    body = response.json()
    assert body["status"] == "basarili"
    assert body["input_tokens"] == 1200
    assert body["result"]["kosullar"][0]["durum"] == "belirsiz"

    records = session.query(ExtractedItemRecord).all()
    assert len(records) == 4  # program + 1 koşul + 1 tarih + 1 adım
    assert all(record.review_status == "bekliyor" for record in records)  # onay olmadan görev yok

    document = client.get(f"/api/documents/{document_id}").json()
    assert document["status"] == "analiz_edildi"

    assert client.get(f"/api/analyses/{body['id']}").json()["result"]["belge_turu"] == "burs"


def test_failed_analysis_is_recorded(client, session):
    from app.models.analysis import Analysis

    document_id = upload_sample(client)
    use_llm(ScriptedLLMClient({"belge_turu": "gecersiz"}))

    response = client.post(f"/api/documents/{document_id}/analyses")
    assert response.status_code == 502
    analysis = session.query(Analysis).one()
    assert analysis.status == "basarisiz"
    assert analysis.error_message


def test_analysis_with_default_fake_provider(client, monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "fake")  # geliştiricinin .env'inden bağımsız olsun
    document_id = upload_sample(client)
    response = client.post(f"/api/documents/{document_id}/analyses")
    assert response.status_code == 201
    assert response.json()["provider"] == "fake"


def test_analysis_unknown_document(client):
    assert client.post("/api/documents/999/analyses").status_code == 404
