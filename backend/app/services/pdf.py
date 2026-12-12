"""PDF'ten sayfa numarasıyla metin çıkarma (FR-02).

Dosya diske yazılmaz: bellekte açılır, metni çıkarılır ve atılır (NFR-02).
"""

from dataclasses import dataclass

import pymupdf

# Tüm belgede bundan az harf/rakam varsa PDF'in taranmış (görüntü) olduğunu varsayıyoruz.
MIN_TOTAL_TEXT_CHARS = 50


class PdfError(Exception):
    """Kullanıcıya gösterilecek, anlaşılır bir PDF hatası."""

    def __init__(self, message: str, status_code: int = 422):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


@dataclass
class PageText:
    page_number: int  # 1'den başlar
    text: str


def extract_pages(pdf_bytes: bytes, max_pages: int) -> list[PageText]:
    """PDF içeriğini sayfa sayfa metne çevirir. Sorun varsa PdfError fırlatır."""
    # Dosya uzantısı değiştirilebilir; gerçek PDF'ler "%PDF-" ile başlar.
    if not pdf_bytes.startswith(b"%PDF-"):
        raise PdfError("Yüklenen dosya bir PDF değil. Lütfen PDF formatında bir dosya yükleyin.", 415)

    try:
        document = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    except Exception:
        raise PdfError("PDF dosyası açılamadı. Dosya bozuk olabilir.")

    with document:
        if document.needs_pass:
            raise PdfError("PDF şifreli. Lütfen şifresiz bir PDF yükleyin.")
        if document.page_count == 0:
            raise PdfError("PDF'te hiç sayfa yok.")
        if document.page_count > max_pages:
            raise PdfError(
                f"PDF {document.page_count} sayfa. En fazla {max_pages} sayfalık belgeler destekleniyor.",
                413,
            )

        pages = []
        for index, page in enumerate(document):
            text = page.get_text("text").strip()
            pages.append(PageText(page_number=index + 1, text=text))

    total_chars = sum(len("".join(page.text.split())) for page in pages)
    if total_chars < MIN_TOTAL_TEXT_CHARS:
        raise PdfError(
            "Bu PDF'ten metin çıkarılamadı. Belge taranmış (görüntü) olabilir; "
            "şu an yalnızca metin tabanlı PDF'ler destekleniyor."
        )
    return pages
