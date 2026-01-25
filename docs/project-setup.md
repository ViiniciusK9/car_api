# Configuração do Projeto

## Banco de Dados

O projeto utiliza SQLAlchemy com Alembic para gerenciar as migrações do banco de dados.

Para aplicar as migrações, execute o seguinte comando:

```bash
poetry run alembic upgrade head
```

## Servidor de Desenvolvimento

Para iniciar o servidor de desenvolvimento, use o seguinte comando:

```bash
poetry run task run
```

O servidor estará disponível em `http://127.0.0.1:8000`.
