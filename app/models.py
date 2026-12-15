from datetime import datetime, timezone

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def agora_utc() -> datetime:
    return datetime.now(timezone.utc)


class RegistroClima(Base):
    __tablename__ = "clima_registros"

    id: Mapped[int] = mapped_column(primary_key=True)
    cidade: Mapped[str] = mapped_column(String(100), index=True)
    pais: Mapped[str] = mapped_column(String(2))
    temperatura: Mapped[float]
    sensacao_termica: Mapped[float]
    umidade: Mapped[int]
    pressao: Mapped[int]
    velocidade_vento: Mapped[float]
    descricao: Mapped[str] = mapped_column(String(100))
    coletado_em: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=agora_utc
    )