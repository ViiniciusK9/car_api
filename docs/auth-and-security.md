# Autenticação e Segurança

A segurança da API é garantida através de tokens JWT (JSON Web Tokens) e hashing de senhas.

## Hashing de Senhas

As senhas dos usuários são armazenadas no banco de dados de forma segura, utilizando o algoritmo Argon2, recomendado pela `pwdlib`.

## Autenticação com JWT

A autenticação é baseada em tokens de acesso Bearer. Para acessar os endpoints protegidos, o cliente deve enviar um token de acesso válido no cabeçalho `Authorization`.

### Geração de Token

- **Endpoint:** `POST /auth/token`
- **Descrição:** Gera um token de acesso JWT com validade de 30 minutos.

### Atualização de Token

- **Endpoint:** `POST /auth/refresh-token`
- **Descrição:** Gera um novo token de acesso a partir de um token válido.

## Controle de Acesso

Endpoints que exigem autenticação são protegidos com `Depends(get_current_user)`.

A verificação de propriedade de um carro é feita pela função `verify_car_ownership`, que garante que apenas o proprietário do carro possa realizar operações de atualização e exclusão.
