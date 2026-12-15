import sys

from sqlalchemy.orm import Session

from app.collector import ErroClimaAPI, buscar_clima
from app.crud import criar_registro
from app.database import Base, SessionLocal, engine
from app.models import RegistroClima


def coletar_e_salvar(db: Session, cidade: str) -> RegistroClima:
    """Busca na OpenWeather e grava no banco (liga as etapas 1 e 2)."""
    dados = buscar_clima(cidade)
    return criar_registro(db, dados)


if __name__ == "__main__":
    cidade = sys.argv[1] if len(sys.argv) > 1 else "Curitiba"
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        try:
            registro = coletar_e_salvar(db, cidade)
            print(
                f"OK: registro {registro.id} salvo - {registro.cidade}, "
                f"{registro.temperatura} graus C, {registro.descricao}"
            )
        except ErroClimaAPI as erro:
            print(f"ERRO: {erro.mensagem}")