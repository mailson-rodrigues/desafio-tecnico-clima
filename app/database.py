import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

load_dotenv()


def montar_url() -> str:
    """Monta a URL de conexao a partir das variaveis de ambiente."""
    url = os.getenv("DATABASE_URL")
    if url:
        return url
    usuario = os.getenv("POSTGRES_USER", "clima_user")
    senha = os.getenv("POSTGRES_PASSWORD", "clima_pass")
    host = os.getenv("POSTGRES_HOST", "localhost")
    porta = os.getenv("POSTGRES_PORT", "5432")
    banco = os.getenv("POSTGRES_DB", "clima_db")
    return f"postgresql+psycopg2://{usuario}:{senha}@{host}:{porta}/{banco}"


engine = create_engine(montar_url(), pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    pass


def get_db():
    """Entrega uma sessao do banco para cada requisicao e a fecha no final."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()