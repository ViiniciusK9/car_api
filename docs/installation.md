# Instalação

Siga estas etapas para configurar o ambiente de desenvolvimento local:

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/seu-usuario/car-api.git
   cd car-api
   ```

2. **Instale as dependências:**

   Use o Poetry para instalar as dependências do projeto:

   ```bash
   poetry install
   ```

3. **Configure as variáveis de ambiente:**

   Crie um arquivo `.env` na raiz do projeto, baseado no arquivo `car_api/core/settings.py`.

   ```env
   DATABASE_URL="sqlite+aiosqlite:///./car.db"
   SECRET_KEY="your-secret-key"
   ALGORITHM="HS256"
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```
