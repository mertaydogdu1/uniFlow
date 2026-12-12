"""Tüm LLM çağrılarının geçtiği tek yer (CLAUDE.md).

Sağlayıcı ve model adı koda gömülmez; .env içindeki LLM_PROVIDER ve LLM_MODEL'den okunur.
Gerçek sağlayıcı (Anthropic, OpenAI, Gemini...) henüz seçilmedi. Seçildiğinde:
  1. LLMClient'tan türeyen yeni bir sınıf yazılır (yalnızca _call metodu),
  2. get_llm_client() içine bir satır eklenir.
Kodun geri kalanı değişmez.
"""

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.config import settings

logger = logging.getLogger("uniflow.llm")


class LLMError(Exception):
    """LLM çağrısı başarısız oldu. Mesaj kullanıcıya gösterilebilir."""


@dataclass
class LLMResult:
    data: dict  # modelin ürettiği JSON
    provider: str
    model: str
    input_tokens: int
    output_tokens: int


class LLMClient(ABC):
    provider_name: str = ""
    model: str = ""

    def generate_json(self, system_prompt: str, user_prompt: str, json_schema: dict) -> LLMResult:
        """Modelden json_schema'ya uyan bir JSON ister ve token kullanımını loglar (NFR-07)."""
        result = self._call(system_prompt, user_prompt, json_schema)
        logger.info(
            "LLM çağrısı: sağlayıcı=%s model=%s girdi_token=%d çıktı_token=%d",
            result.provider,
            result.model,
            result.input_tokens,
            result.output_tokens,
        )
        return result

    @abstractmethod
    def _call(self, system_prompt: str, user_prompt: str, json_schema: dict) -> LLMResult:
        """Sağlayıcıya özel API çağrısı. Her sağlayıcı sınıfı yalnızca bunu yazar."""


class FakeLLMClient(LLMClient):
    """Gerçek API çağırmayan sahte sağlayıcı. Geliştirme ve testler içindir.

    Belgeyi gerçekten okumaz; bu yüzden hiçbir bilgiyi 'bulmuş' gibi davranmaz, boş bir sonuç döner.
    """

    provider_name = "fake"
    model = "fake"

    def _call(self, system_prompt: str, user_prompt: str, json_schema: dict) -> LLMResult:
        return LLMResult(
            data={"belge_turu": "bilinmiyor"},
            provider=self.provider_name,
            model=self.model,
            input_tokens=0,
            output_tokens=0,
        )


def get_llm_client() -> LLMClient:
    """.env'deki LLM_PROVIDER değerine göre doğru istemciyi döndürür."""
    provider = settings.llm_provider.strip().lower()
    if provider == "fake":
        return FakeLLMClient()
    # Gerçek sağlayıcı seçildiğinde buraya eklenecek, örn.:
    # if provider == "anthropic":
    #     return AnthropicClient(api_key=settings.llm_api_key, model=settings.llm_model)
    raise LLMError(f"'{settings.llm_provider}' LLM sağlayıcısı henüz desteklenmiyor. .env dosyasını kontrol edin.")
