"""AI analizi ve çıkarılan bilgi tabloları (bkz. docs/veri-modeli.md)."""

from datetime import date, datetime

from sqlalchemy import JSON, Column, Text
from sqlmodel import Field, SQLModel

from app.models.document import utc_now


class AnalysisStatus:
    SUCCESS = "basarili"
    FAILED = "basarisiz"


class ReviewStatus:
    """Kullanıcı onayı — madde 6'da kullanılacak. Şimdilik her bilgi 'bekliyor'."""

    PENDING = "bekliyor"
    APPROVED = "onaylandi"
    EDITED = "duzenlendi"
    REJECTED = "reddedildi"


class Analysis(SQLModel, table=True):
    __tablename__ = "analyses"

    id: int | None = Field(default=None, primary_key=True)
    document_id: int = Field(foreign_key="documents.id", index=True)
    status: str
    provider: str
    model: str
    prompt_version: str
    # Maliyet takibi (NFR-07)
    input_tokens: int = 0
    output_tokens: int = 0
    duration_ms: int = 0
    result_json: dict | None = Field(default=None, sa_column=Column(JSON))
    error_message: str | None = None
    created_at: datetime = Field(default_factory=utc_now)


class ExtractedItemRecord(SQLModel, table=True):
    __tablename__ = "extracted_items"

    id: int | None = Field(default=None, primary_key=True)
    analysis_id: int = Field(foreign_key="analyses.id", index=True)
    category: str  # program | kosul | belge | tarih | adim
    deger: str = Field(sa_column=Column(Text, nullable=False))
    kaynak_sayfa: int | None = None
    kaynak_alinti: str | None = Field(default=None, sa_column=Column(Text))
    durum: str  # kesin | belirsiz | celiskili | belirlenemedi
    tarih: date | None = None
    sira: int | None = None
    alternatifler: list = Field(default_factory=list, sa_column=Column(JSON))

    # Madde 6 (kullanıcı onayı) için hazır alanlar.
    review_status: str = ReviewStatus.PENDING
    user_value: str | None = Field(default=None, sa_column=Column(Text))
    reviewed_at: datetime | None = None
