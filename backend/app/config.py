"""Uygulama ayarları. Değerler backend/.env dosyasından (yoksa ortam değişkenlerinden) okunur."""

from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BACKEND_DIR / ".env", extra="ignore")

    # LLM — sağlayıcı ve model adı koda gömülmez (CLAUDE.md).
    llm_provider: str = "fake"
    llm_model: str = ""
    llm_api_key: str = ""

    # Yükleme sınırları (NFR-07). Ekip değiştirebilir.
    max_upload_mb: int = 10
    max_pages: int = 30

    database_url: str = f"sqlite:///{BACKEND_DIR / 'uniflow.db'}"
    frontend_origin: str = "http://localhost:5173"

    @property
    def max_upload_bytes(self) -> int:
        return self.max_upload_mb * 1024 * 1024


settings = Settings()
