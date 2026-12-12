import pymupdf
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401  (tabloları kaydeder)
from app.db import get_session
from app.main import app


def make_pdf(page_texts: list[str]) -> bytes:
    """Verilen metinlerle sentetik bir PDF üretir. Boş metin = metinsiz sayfa."""
    document = pymupdf.open()
    for text in page_texts:
        page = document.new_page()
        if text:
            # insert_htmlbox Türkçe karakterleri (ş, ğ, ı, İ) doğru yazar.
            page.insert_htmlbox(pymupdf.Rect(50, 50, 550, 800), text)
    data = document.tobytes()
    document.close()
    return data


@pytest.fixture
def session():
    # Her test için bellekte, boş bir veritabanı.
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session


@pytest.fixture
def client(session):
    app.dependency_overrides[get_session] = lambda: session
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
