"""Yüklenen belge ve sayfa metinleri tabloları (bkz. docs/veri-modeli.md)."""

from datetime import datetime, timezone

from sqlalchemy import Column, Text, UniqueConstraint
from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class DocumentStatus:
    TEXT_EXTRACTED = "metin_cikarildi"
    ANALYZED = "analiz_edildi"
    ERROR = "hata"


class Document(SQLModel, table=True):
    __tablename__ = "documents"

    id: int | None = Field(default=None, primary_key=True)
    original_filename: str
    size_bytes: int
    page_count: int
    status: str = DocumentStatus.TEXT_EXTRACTED
    created_at: datetime = Field(default_factory=utc_now)


class DocumentPage(SQLModel, table=True):
    __tablename__ = "document_pages"
    __table_args__ = (UniqueConstraint("document_id", "page_number"),)

    id: int | None = Field(default=None, primary_key=True)
    document_id: int = Field(foreign_key="documents.id", index=True)
    page_number: int  # 1'den başlar
    text: str = Field(sa_column=Column(Text, nullable=False))
    char_count: int
