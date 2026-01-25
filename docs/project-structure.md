# Estrutura do Projeto

A estrutura de diretórios e arquivos do projeto é a seguinte:

```
/
├── car_api/                # Módulo principal da aplicação
│   ├── core/               # Configurações centrais (BD, segurança)
│   ├── models/             # Modelos de dados SQLAlchemy
│   ├── routers/            # Endpoints da API (FastAPI routers)
│   ├── schemas/            # Esquemas Pydantic (validação de dados)
│   └── app.py              # Ponto de entrada da aplicação FastAPI
├── migrations/             # Arquivos de migração do Alembic
├── tests/                  # Testes automatizados
├── .gitignore              # Arquivos e diretórios ignorados pelo Git
├── alembic.ini             # Configuração do Alembic
├── mkdocs.yml              # Configuração do MkDocs
├── poetry.lock             # Dependências bloqueadas
├── pyproject.toml          # Configurações do projeto e dependências
└── README.md               # Documentação inicial
```
