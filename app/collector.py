import json
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

URL_BASE = "https://api.openweathermap.org/data/2.5/weather"


class ErroClimaAPI(Exception):
    """Erro ao consultar a API da OpenWeather."""

    def __init__(self, mensagem: str, status_code: int = 502):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status_code = status_code


def buscar_clima(cidade: str) -> dict:
    """Faz o GET na OpenWeather e devolve so os campos que nos interessam."""
    chave = os.getenv("OPENWEATHER_API_KEY")
    if not chave:
        raise ErroClimaAPI("OPENWEATHER_API_KEY nao configurada no .env", 500)

    parametros = {
        "q": cidade,
        "appid": chave,
        "units": "metric",
        "lang": "pt_br",
    }

    try:
        resposta = requests.get(URL_BASE, params=parametros, timeout=10)
    except requests.RequestException as erro:
        raise ErroClimaAPI(f"Falha de conexao com a OpenWeather: {erro}") from erro

    if resposta.status_code == 404:
        raise ErroClimaAPI(f"Cidade '{cidade}' nao encontrada", 404)
    if resposta.status_code == 401:
        raise ErroClimaAPI("Chave da OpenWeather invalida ou ainda nao ativada", 502)
    if resposta.status_code != 200:
        raise ErroClimaAPI(f"OpenWeather respondeu {resposta.status_code}", 502)

    return extrair_campos(resposta.json())


def extrair_campos(dados: dict) -> dict:
    """Transforma o JSON da OpenWeather em um dicionario simples."""
    return {
        "cidade": dados["name"],
        "pais": dados["sys"]["country"],
        "temperatura": dados["main"]["temp"],
        "sensacao_termica": dados["main"]["feels_like"],
        "umidade": dados["main"]["humidity"],
        "pressao": dados["main"]["pressure"],
        "velocidade_vento": dados["wind"]["speed"],
        "descricao": dados["weather"][0]["description"],
    }


if __name__ == "__main__":
    cidade = sys.argv[1] if len(sys.argv) > 1 else "Curitiba"
    try:
        print(json.dumps(buscar_clima(cidade), indent=2, ensure_ascii=False))
    except ErroClimaAPI as erro:
        print(f"ERRO: {erro.mensagem}")