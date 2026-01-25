# API Endpoints

A API da Car API é dividida nos seguintes recursos:

## Autenticação

- `POST /auth/token`: Gera um token de acesso.
- `POST /auth/refresh-token`: Atualiza um token de acesso.

## Usuários

- `POST /users/`: Cria um novo usuário.
- `GET /users/`: Lista os usuários.
- `GET /users/{user_id}`: Busca um usuário pelo ID.
- `PUT /users/{user_id}`: Atualiza um usuário.
- `DELETE /users/{user_id}`: Deleta um usuário.

## Marcas

- `POST /brands/`: Cria uma nova marca.
- `GET /brands/`: Lista as marcas.
- `GET /brands/{brand_id}`: Busca uma marca pelo ID.
- `PUT /brands/{brand_id}`: Atualiza uma marca.
- `DELETE /brands/{brand_id}`: Deleta uma marca.

## Carros

- `POST /cars/`: Cria um novo carro.
- `GET /cars/`: Lista os carros.
- `GET /cars/{car_id}`: Busca um carro pelo ID.
- `PUT /cars/{car_id}`: Atualiza um carro.
- `DELETE /cars/{car_id}`: Deleta um carro.
