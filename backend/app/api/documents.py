"""Belge yükleme uçları (FR-01, FR-02)."""

from fastapi import APIRouter, Depends, HTTPException, UploadFile
from sqlmodel import Session, select

from app.config import settings
from app.db import get_session
from app.models.document import Document, DocumentPage
from app.schemas.document import DocumentRead, PageRead
from app.services.pdf import PdfError, extract_pages

router = APIRouter(prefix="/api/documents", tags=["documents"])


def build_document_read(document: Document, pages: list[DocumentPage]) -> DocumentRead:
    return DocumentRead(
        id=document.id,
        original_filename=document.original_filename,
        size_bytes=document.size_bytes,
        page_count=document.page_count,
        status=document.status,
        created_at=document.created_at,
        empty_pages=[page.page_number for page in pages if page.char_count == 0],
        pages=[PageRead(page_number=p.page_number, char_count=p.char_count, text=p.text) for p in pages],
    )


@router.post("", response_model=DocumentRead, status_code=201)
async def upload_document(file: UploadFile, session: Session = Depends(get_session)):
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(415, "Yalnızca PDF dosyaları yüklenebilir.")

    # Sınırdan bir bayt fazlasını okuyoruz: dosya sınırı aşıyorsa tamamını belleğe almadan anlarız.
    content = await file.read(settings.max_upload_bytes + 1)
    await file.close()
    if len(content) > settings.max_upload_bytes:
        raise HTTPException(413, f"Dosya çok büyük. En fazla {settings.max_upload_mb} MB yüklenebilir.")
    if len(content) == 0:
        raise HTTPException(400, "Yüklenen dosya boş.")

    try:
        page_texts = extract_pages(content, settings.max_pages)
    except PdfError as error:
        raise HTTPException(error.status_code, error.message)

    document = Document(
        original_filename=file.filename,
        size_bytes=len(content),
        page_count=len(page_texts),
    )
    session.add(document)
    session.flush()  # document.id oluşsun diye

    pages = [
        DocumentPage(
            document_id=document.id,
            page_number=page.page_number,
            text=page.text,
            char_count=len(page.text),
        )
        for page in page_texts
    ]
    session.add_all(pages)
    session.commit()
    session.refresh(document)
    # Dosya içeriği (content) burada kapsam dışına çıkar; diske hiç yazılmadı.
    return build_document_read(document, pages)


@router.get("/{document_id}", response_model=DocumentRead)
def get_document(document_id: int, session: Session = Depends(get_session)):
    document = session.get(Document, document_id)
    if document is None:
        raise HTTPException(404, "Belge bulunamadı.")
    pages = session.exec(
        select(DocumentPage).where(DocumentPage.document_id == document_id).order_by(DocumentPage.page_number)
    ).all()
    return build_document_read(document, list(pages))
