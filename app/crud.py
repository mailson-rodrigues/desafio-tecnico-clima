from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import RegistroClima


def criar_registro(db: Session, dados: dict) -> RegistroClima:
    registro = RegistroClima(**dados)
    db.add(registro)
    db.commit()
    db.refresh(registro)
    return registro


def listar_registros(
    db: Session, cidade: str | None = None, limit: int = 100, offset: int = 0
) -> list[RegistroClima]:
    consulta = select(RegistroClima)
    if cidade:
        consulta = consulta.where(RegistroClima.cidade.ilike(f"%{cidade}%"))
    consulta = (
        consulta.order_by(RegistroClima.coletado_em.desc())
        .limit(limit)
        .offset(offset)
    )
    return list(db.scalars(consulta).all())


def buscar_registro(db: Session, registro_id: int) -> RegistroClima | None:
    return db.get(RegistroClima, registro_id)