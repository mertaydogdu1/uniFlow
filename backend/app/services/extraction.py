"""Sayfa metinlerinden başvuru bilgilerini çıkarır (FR-03, FR-04)."""

from pydantic import ValidationError

from app.schemas.extraction import ExtractionResult
from app.services.llm import LLMClient, LLMResult

# İstem her değiştiğinde artırın; analiz kayıtlarında hangi istemin kullanıldığı görünür.
PROMPT_VERSION = "v1"

SYSTEM_PROMPT = """Sen, Türkçe burs ve staj başvuru yönergelerinden bilgi çıkaran bir asistansın.

Görevin: başvuru koşullarını, gerekli belgeleri, son tarihleri ve başvuru adımlarını
verilen JSON şemasına uygun biçimde çıkarmak.

Kesin kurallar:
1. YALNIZCA belgede yazan bilgiyi kullan. Kendi bilgini, tahminini veya genel varsayımları ekleme.
2. Her bilgi için:
   - deger: bilginin kendisi, belgedeki ifadeye sadık kalarak
   - kaynak_sayfa: bilginin geçtiği sayfa numarası ("=== SAYFA n ===" etiketindeki n)
   - kaynak_alinti: o sayfadan kelimesi kelimesine, en fazla 300 karakterlik kısa alıntı
   - durum: aşağıdakilerden biri
3. durum değerleri:
   - "kesin": bilgi belgede açıkça yazıyor ve kaynağını gösterebiliyorsun
   - "belirsiz": ifade net değil veya kaynağını tam gösteremiyorsun
   - "celiskili": belgede aynı konuda birbirinden farklı değerler var. Değerleri BİRLEŞTİRME:
     birini deger'e, diğerlerini kaynaklarıyla birlikte alternatifler listesine yaz
   - "belirlenemedi": bu bilgi belgede yok (ör. son tarih hiç yazmıyor). deger'e
     "Belgede belirtilmemiş" yaz, kaynak_sayfa ve kaynak_alinti boş kalsın
4. Son tarihlerde tarih belgede net ise "tarih" alanına YYYY-AA-GG biçiminde yaz; net değilse boş bırak.
5. Başvuru adımlarını belgedeki sırayla ver ve "sira" alanını 1'den başlat.
6. Öğrencinin uygun olup olmadığına karar verme; yalnızca belgede yazan koşulları listele.
"""


class ExtractionError(Exception):
    """Model çıktısı beklenen şemaya uymadı."""


def build_document_text(pages: list[tuple[int, str]]) -> str:
    """Sayfaları, modelin kaynak sayfasını gösterebilmesi için etiketleyerek birleştirir."""
    parts = []
    for page_number, text in pages:
        parts.append(f"=== SAYFA {page_number} ===\n{text or '(bu sayfada metin yok)'}")
    return "\n\n".join(parts)


def extract_information(pages: list[tuple[int, str]], llm: LLMClient) -> tuple[ExtractionResult, LLMResult]:
    """Belge metnini modele gönderir ve çıktıyı şemaya göre doğrular.

    MVP'de belge en fazla 30 sayfa olduğu için tek çağrı yeterli. Daha uzun belgeler gerekirse
    metin burada parçalara bölünüp sonuçlar birleştirilebilir.
    """
    user_prompt = "Aşağıdaki başvuru yönergesinden bilgileri çıkar.\n\n" + build_document_text(pages)
    llm_result = llm.generate_json(SYSTEM_PROMPT, user_prompt, ExtractionResult.model_json_schema())

    try:
        result = ExtractionResult.model_validate(llm_result.data)
    except ValidationError as error:
        raise ExtractionError(f"Model çıktısı beklenen biçimde değil: {error.error_count()} hata.") from error

    # Madde 6: alıntının gerçekten kaynak sayfada geçip geçmediğinin kontrolü burada eklenecek.
    return result, llm_result
