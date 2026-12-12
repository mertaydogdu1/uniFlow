"""Veritabanı bağlantısı. MVP'de SQLite; DATABASE_URL değiştirilerek PostgreSQL'e geçilebilir."""

from sqlmodel import Session, SQLModel, create_engine

from app.config import settings

# SQLite, FastAPI'nin farklı thread'lerinden erişilebilmesi için bu ayarı ister.
connect_args = {"check_same_thread": False} if settings.database_url.startswith("sqlite") else {}
engine = create_engine(settings.database_url, connect_args=connect_args)


def create_db_and_tables() -> None:
    # Tabloların metadata'ya kaydolması için modelleri içe aktarıyoruz.
    import app.models  # noqa: F401

    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
