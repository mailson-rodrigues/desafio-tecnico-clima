from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ClimaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cidade: str
    pais: str
    temperatura: float
    sensacao_termica: float
    umidade: int
    pressao: int
    velocidade_vento: float
    descricao: str
    coletado_em: datetime