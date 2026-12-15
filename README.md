# API de Clima: OpenWeather, PostgreSQL, FastAPI e Docker

Projeto da avaliação técnica para Desenvolvedor de Software Pleno. O sistema consulta o clima atual de uma cidade na API da OpenWeather, grava os dados em um banco PostgreSQL e os disponibiliza por uma API REST, tudo em contêineres Docker.

## Fluxo

OpenWeather (GET) -> coletor em Python -> PostgreSQL -> API REST (FastAPI) -> consulta via Swagger ou curl

![Swagger da API](docs/swagger.png)

## Tecnologias

Python 3.12, FastAPI, SQLAlchemy, PostgreSQL 16, Docker e Docker Compose, Requests, python-dotenv.

## Estrutura do projeto

```text
app/
  collector.py   # GET na OpenWeather com parâmetros dinâmicos e chave de API
  database.py    # conexão com o PostgreSQL
  models.py      # tabela clima_registros
  crud.py        # leitura e gravação no banco
  servico.py     # coleta + gravação
  schemas.py     # formato das respostas da API
  main.py        # rotas da API REST
docs/
  swagger.png    # print da documentação Swagger
Dockerfile
.dockerignore
docker-compose.yml
requirements.txt
.env.example
```

## Estrutura do banco de dados

Tabela `clima_registros`:

| Coluna | Tipo | Descrição |
| --- | --- | --- |
| id | integer (PK) | identificador |
| cidade | varchar(100) | nome da cidade (indexado) |
| pais | varchar(2) | código do país |
| temperatura | double precision | °C |
| sensacao_termica | double precision | °C |
| umidade | integer | % |
| pressao | integer | hPa |
| velocidade_vento | double precision | m/s |
| descricao | varchar(100) | descrição do tempo |
| coletado_em | timestamptz | data e hora da coleta |

## Como executar

Pré-requisitos: Git, Docker Desktop e uma chave gratuita da [OpenWeather](https://openweathermap.org/api).

1. Clone o repositório:
   `git clone https://github.com/mailson-rodrigues/desafio-tecnico-clima.git`
2. Entre na pasta: `cd desafio-tecnico-clima`
3. Crie o arquivo de variáveis: `copy .env.example .env` (Windows) ou `cp .env.example .env` (Linux/Mac)
4. Abra o `.env` e coloque sua chave em `OPENWEATHER_API_KEY`. Se a porta 5432 do seu computador estiver ocupada, troque `POSTGRES_PORT` para 5433
5. Suba o ambiente: `docker compose up --build -d`
6. Aguarde e confira: `docker compose ps` (os dois serviços devem estar ativos)

Para encerrar: `docker compose down` (use `-v` para apagar também os dados).

## Acessando os dados remotamente

A API fica em `http://localhost:8000`. Documentação interativa (Swagger): `http://localhost:8000/docs`.

| Método | Rota | Descrição |
| --- | --- | --- |
| GET | /health | verifica a API e o banco |
| POST | /clima/coletar?cidade=Curitiba | consulta a OpenWeather e grava no banco |
| GET | /clima | lista registros (filtros: cidade, limit, offset) |
| GET | /clima/{id} | busca um registro pelo id |

Exemplos (no PowerShell do Windows, use `curl.exe` no lugar de `curl`):

```bash
curl -X POST "http://localhost:8000/clima/coletar?cidade=Curitiba"
curl "http://localhost:8000/clima?cidade=Curitiba&limit=5"
curl "http://localhost:8000/clima/1"
```

## Execução local sem Docker (opcional)

Suba só o banco (`docker compose up -d db`), crie e ative um ambiente virtual, rode `pip install -r requirements.txt` e inicie com `uvicorn app.main:app --reload`.

## Decisões técnicas

- Chave da API e senhas ficam no `.env`, fora do Git; o `.env.example` mostra o formato.
- A tabela é criada automaticamente na inicialização da API.
- Cada coleta gera um novo registro, o que forma um histórico por cidade.
- A API trata erros da OpenWeather (cidade inexistente, chave inválida, falha de rede) com status HTTP adequados.

## Melhorias futuras

Testes automatizados, migrações com Alembic, coleta agendada e autenticação na API.

## Autor

Mailson de Paula Freitas Rodrigues, [GitHub](https://github.com/mailson-rodrigues)
