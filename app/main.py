from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import text
from sqlalchemy.orm import Session

from app import crud
from app.collector import ErroClimaAPI
from app.database import Base, engine, get_db
from app.schemas import ClimaOut
from app.servico import coletar_e_salvar


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Cria a tabela se ela ainda nao existir
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="API de Clima",
    description="Coleta dados da OpenWeather, guarda no PostgreSQL e permite consultar.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/health", tags=["Sistema"])
def health(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"status": "ok"}


@app.post("/clima/coletar", response_model=ClimaOut, status_code=201, tags=["Clima"])
def coletar(cidade: str = Query(..., min_length=2), db: Session = Depends(get_db)):
    try:
        return coletar_e_salvar(db, cidade)
    except ErroClimaAPI as erro:
        status = 404 if erro.status_code == 404 else 502
        raise HTTPException(status_code=status, detail=erro.mensagem)


@app.get("/clima", response_model=list[ClimaOut], tags=["Clima"])
def listar(
    cidade: str | None = None,
    limit: int = Query(100, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    return crud.listar_registros(db, cidade=cidade, limit=limit, offset=offset)


@app.get("/clima/{registro_id}", response_model=ClimaOut, tags=["Clima"])
def detalhar(registro_id: int, db: Session = Depends(get_db)):
    registro = crud.buscar_registro(db, registro_id)
    if registro is None:
        raise HTTPException(status_code=404, detail="Registro nao encontrado")
    return registro