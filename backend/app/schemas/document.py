"""Belge API'sinin yanıt şemaları."""

from datetime import datetime

from pydantic import BaseModel


class PageRead(BaseModel):
    page_number: int
    char_count: int
    text: str


class DocumentRead(BaseModel):
    id: int
    original_filename: str
    size_bytes: int
    page_count: int
    status: str
    created_at: datetime
    # Metin bulunmayan sayfalar (ör. yalnızca görsel içeren kapak). Kullanıcıya uyarı olarak gösterilebilir.
    empty_pages: list[int]
    pages: list[PageRead]
