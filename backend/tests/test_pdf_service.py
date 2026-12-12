import pytest

from app.services.pdf import PdfError, extract_pages
from tests.conftest import make_pdf

LONG_TEXT = "Başvuru sahibi lisans öğrencisi olmalı ve genel not ortalaması en az 2,50 olmalıdır."


def test_extracts_text_with_page_numbers():
    pdf = make_pdf([LONG_TEXT, "İkinci sayfa: son başvuru tarihi 15 Mart 2027."])
    pages = extract_pages(pdf, max_pages=30)
    assert [p.page_number for p in pages] == [1, 2]
    assert "öğrencisi" in pages[0].text
    assert "15 Mart 2027" in pages[1].text


def test_empty_page_kept_with_its_number():
    pdf = make_pdf(["", LONG_TEXT])
    pages = extract_pages(pdf, max_pages=30)
    assert pages[0].text == ""
    assert pages[1].page_number == 2


def test_rejects_non_pdf_bytes():
    with pytest.raises(PdfError) as error:
        extract_pages(b"merhaba, ben bir metin dosyasiyim", max_pages=30)
    assert error.value.status_code == 415


def test_rejects_too_many_pages():
    pdf = make_pdf([LONG_TEXT] * 4)
    with pytest.raises(PdfError) as error:
        extract_pages(pdf, max_pages=3)
    assert error.value.status_code == 413


def test_rejects_pdf_without_text():
    # Taranmış PDF'i taklit eder: sayfalar var ama metin yok.
    pdf = make_pdf(["", ""])
    with pytest.raises(PdfError) as error:
        extract_pages(pdf, max_pages=30)
    assert "taranmış" in error.value.message


def test_rejects_corrupt_pdf():
    with pytest.raises(PdfError):
        extract_pages(b"%PDF-1.7 bozuk icerik", max_pages=30)
