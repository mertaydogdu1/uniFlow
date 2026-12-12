from app.config import settings
from tests.conftest import make_pdf

TEXT = "Örnek Burs Programı başvuru yönergesi. Başvurular 15 Mart 2027 tarihine kadar alınır."


def upload(client, content: bytes, filename: str = "yonerge.pdf"):
    return client.post("/api/documents", files={"file": (filename, content, "application/pdf")})


def test_upload_pdf_returns_pages(client):
    response = upload(client, make_pdf([TEXT, ""]))
    assert response.status_code == 201
    body = response.json()
    assert body["page_count"] == 2
    assert body["status"] == "metin_cikarildi"
    assert body["empty_pages"] == [2]
    assert "15 Mart 2027" in body["pages"][0]["text"]


def test_uploaded_document_can_be_read_back(client):
    document_id = upload(client, make_pdf([TEXT])).json()["id"]
    response = client.get(f"/api/documents/{document_id}")
    assert response.status_code == 200
    assert response.json()["pages"][0]["page_number"] == 1


def test_unknown_document_returns_404(client):
    assert client.get("/api/documents/999").status_code == 404


def test_rejects_non_pdf_extension(client):
    response = upload(client, b"merhaba", filename="notlar.txt")
    assert response.status_code == 415


def test_rejects_fake_pdf_with_pdf_extension(client):
    response = upload(client, b"bu aslinda pdf degil", filename="sahte.pdf")
    assert response.status_code == 415


def test_rejects_too_large_file(client, monkeypatch):
    monkeypatch.setattr(settings, "max_upload_mb", 0)  # sınır 0 MB → her dosya büyük
    response = upload(client, make_pdf([TEXT]))
    assert response.status_code == 413
    assert "MB" in response.json()["detail"]


def test_rejects_scanned_pdf_with_clear_message(client):
    response = upload(client, make_pdf(["", ""]))
    assert response.status_code == 422
    assert "taranmış" in response.json()["detail"]
