# Deploy

Esta seção fornece um guia básico para fazer o deploy da aplicação.

## Servidor de Aplicação

É recomendado usar um servidor de aplicação ASGI, como o `Uvicorn`, para executar a aplicação em produção.

```bash
uvicorn car_api.app:app --host 0.0.0.0 --port 80
```

## Docker

Você pode criar um `Dockerfile` para conteinerizar a aplicação e facilitar o deploy em ambientes como Kubernetes, Docker Swarm ou serviços de nuvem que suportam contêineres.

### Exemplo de Dockerfile

```Dockerfile
# Use uma imagem base do Python
FROM python:3.13-slim

# Defina o diretório de trabalho
WORKDIR /app

# Copie os arquivos de dependências
COPY poetry.lock pyproject.toml ./ 

# Instale o Poetry e as dependências do projeto
RUN pip install poetry && \
    poetry config virtualenvs.create false && \
    poetry install --no-dev --no-root

# Copie o código da aplicação
COPY ./car_api /app/car_api

# Exponha a porta
EXPOSE 80

# Comando para iniciar a aplicação
CMD ["uvicorn", "car_api.app:app", "--host", "0.0.0.0", "--port", "80"]
```
