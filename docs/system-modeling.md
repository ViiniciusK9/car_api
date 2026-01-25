# Modelagem do Sistema

Esta seção descreve a arquitetura e a modelagem de dados do sistema.

## Modelos de Dados (ERD)

O diagrama de entidade-relacionamento (ERD) abaixo ilustra a estrutura do banco de dados:

```mermaid
erDiagram
    users {
        int id PK
        string username
        string password
        string email
        datetime created_at
        datetime updated_at
    }
    brands {
        int id PK
        string name
        bool is_active
        string description
        datetime created_at
        datetime updated_at
    }
    cars {
        int id PK
        string model
        int factory_year
        int model_year
        string color
        string plate
        string fuel_type
        string transmission
        decimal price
        string description
        bool is_available
        int brand_id FK
        int owner_id FK
        datetime created_at
        datetime updated_at
    }
    users ||--o{ cars : "owns"
    brands ||--o{ cars : "has"
```

## Arquitetura do Sistema

O diagrama a seguir representa a arquitetura geral da aplicação:

```mermaid
graph TD
    subgraph "Cliente"
        A[Usuário]
    end

    subgraph "Aplicação"
        B[API FastAPI]
        subgraph "Banco de Dados"
            C[SQLite]
        end
    end

    A -->|Requisições HTTP| B
    B -->|Consultas SQL| C
```

## Fluxo de Autenticação

```mermaid
sequenceDiagram
    participant Usuário
    participant API
    participant Banco de Dados

    Usuário->>API: POST /auth/token (email, senha)
    API->>Banco de Dados: Buscar usuário pelo email
    Banco de Dados-->>API: Retorna dados do usuário
    API->>API: Verificar senha
    alt Senha correta
        API->>API: Gerar token JWT
        API-->>Usuário: Retorna token de acesso
    else Senha incorreta
        API-->>Usuário: Retorna erro 401 Unauthorized
    end
```

## Fluxo CRUD de Carros

```mermaid
sequenceDiagram
    participant Usuário
    participant API
    participant Banco de Dados

    Usuário->>API: POST /cars/ (dados do carro)
    API->>Banco de Dados: Inserir novo carro
    Banco de Dados-->>API: Retorna carro criado
    API-->>Usuário: Retorna carro criado

    Usuário->>API: GET /cars/
    API->>Banco de Dados: Buscar todos os carros
    Banco de Dados-->>API: Retorna lista de carros
    API-->>Usuário: Retorna lista de carros

    Usuário->>API: PUT /cars/{car_id} (dados atualizados)
    API->>Banco de Dados: Atualizar carro
    Banco de Dados-->>API: Retorna carro atualizado
    API-->>Usuário: Retorna carro atualizado

    Usuário->>API: DELETE /cars/{car_id}
    API->>Banco de Dados: Deletar carro
    Banco de Dados-->>API: Confirmação
    API-->>Usuário: Retorna 204 No Content
```

## Fluxo de Segurança

```mermaid
sequenceDiagram
    participant Usuário
    participant API

    Usuário->>API: Requisição para endpoint protegido
    alt Token ausente ou inválido
        API-->>Usuário: Retorna erro 401 Unauthorized
    else Token válido
        API->>API: Decodificar token e obter ID do usuário
        API-->>Usuário: Processa a requisição e retorna os dados
    end
```
