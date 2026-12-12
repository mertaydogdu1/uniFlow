import pytest
from pydantic import ValidationError

from app.schemas.extraction import ExtractedItem, ExtractionResult, ItemStatus


def make_item(**overrides):
    data = {
        "deger": "Lisans öğrencisi olmak",
        "kaynak_sayfa": 2,
        "kaynak_alinti": "Başvuru sahibi lisans öğrencisi olmalıdır.",
        "durum": "kesin",
    }
    data.update(overrides)
    return data


def test_kesin_item_with_source_stays_kesin():
    item = ExtractedItem.model_validate(make_item())
    assert item.durum == ItemStatus.KESIN


def test_kesin_without_page_becomes_belirsiz():
    item = ExtractedItem.model_validate(make_item(kaynak_sayfa=None))
    assert item.durum == ItemStatus.BELIRSIZ


def test_kesin_with_empty_quote_becomes_belirsiz():
    item = ExtractedItem.model_validate(make_item(kaynak_alinti="   "))
    assert item.durum == ItemStatus.BELIRSIZ


def test_celiskili_requires_alternative():
    with pytest.raises(ValidationError):
        ExtractedItem.model_validate(make_item(durum="celiskili"))


def test_celiskili_with_alternative_is_valid():
    item = ExtractedItem.model_validate(
        make_item(
            deger="15 Mart 2027",
            durum="celiskili",
            alternatifler=[{"deger": "20 Mart 2027", "kaynak_sayfa": 4, "kaynak_alinti": "son gün 20 Mart 2027"}],
        )
    )
    assert item.durum == ItemStatus.CELISKILI
    assert item.alternatifler[0].kaynak_sayfa == 4


def test_page_number_must_be_positive():
    with pytest.raises(ValidationError):
        ExtractedItem.model_validate(make_item(kaynak_sayfa=0))


def test_unknown_status_rejected():
    with pytest.raises(ValidationError):
        ExtractedItem.model_validate(make_item(durum="muhtemelen"))


def test_full_result_and_all_items():
    result = ExtractionResult.model_validate(
        {
            "belge_turu": "burs",
            "program_adi": make_item(deger="Örnek Burs Programı"),
            "kosullar": [make_item()],
            "gerekli_belgeler": [make_item(deger="Öğrenci belgesi")],
            "son_tarihler": [make_item(deger="15 Mart 2027", tarih="2027-03-15")],
            "basvuru_adimlari": [make_item(deger="Formu doldur", sira=1)],
        }
    )
    categories = [category for category, _ in result.all_items()]
    assert categories == ["program", "kosul", "belge", "tarih", "adim"]
    assert str(result.son_tarihler[0].tarih) == "2027-03-15"


def test_empty_result_is_valid():
    # Belgede hiçbir bilgi bulunamazsa boş listeler geçerli bir sonuçtur.
    result = ExtractionResult.model_validate({"belge_turu": "bilinmiyor"})
    assert result.all_items() == []
