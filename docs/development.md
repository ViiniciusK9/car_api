# Desenvolvimento

## Ferramentas

- **FastAPI:** Framework web para construção de APIs.
- **SQLAlchemy:** ORM para interação com o banco de dados.
- **Alembic:** Ferramenta para migrações de banco de dados.
- **Pydantic:** Validação de dados.
- **Poetry:** Gerenciamento de dependências.
- **Ruff:** Linter e formatador de código.
- **Taskipy:** Executor de tarefas de linha de comando.

## Executando a Aplicação

Para iniciar o servidor de desenvolvimento, execute:

```bash
poetry run task run
```

## Migrações do Banco de Dados

Para criar uma nova migração, use o comando:

```bash
poetry run alembic revision --autogenerate -m "Descrição da migração"
```

Para aplicar as migrações:

```bash
poetry run alembic upgrade head
```
