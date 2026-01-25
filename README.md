
## Commit Standards

| Emoji | Code | Tag | Type | Description |
| :---: | :---: | :--- | :--- | :--- |
| ✨ | `:sparkles:` | `feat` | Features | Introduces a new feature to the codebase |
| 🐛 | `:bug:` | `fix` | Bug Fixes | Fixes a bug or an issue |
| ♻️ | `:recycle:` | `refactor` | Refactoring | Code changes that neither fix a bug nor add a feature |
| 📝 | `:memo:` | `docs` | Documentation | Documentation only changes |
| 🎨 | `:art:` | `style` | Styles | Changes that do not affect the meaning of the code (white-space, formatting, etc.) |
| 🚀 | `:rocket:` | `perf` | Performance | A code change that improves performance |
| ✅ | `:white_check_mark:` | `test` | Tests | Adding missing tests or correcting existing tests |
| 🔧 | `:wrench:` | `chore` | Chores | Routine tasks, maintenance, or build configuration changes |

## 🚀 Tech Stack & Tools

- **FastAPI**: A modern, fast (high-performance), web framework for building APIs with Python 3.10+ based on standard Python type hints.
- **Uvicorn**: An ASGI server that is used to run the FastAPI application.
- **SQLAlchemy**: A SQL toolkit and Object-Relational Mapper (ORM) that gives application developers the full power and flexibility of SQL.
- **Pydantic**: A library for data validation and settings management using Python type annotations.
- **Alembic**: A lightweight database migration tool for usage with the SQLAlchemy Database Toolkit.
- **pwdlib**: A modern password hashing and verification library.
- **PyJWT**: A Python library for encoding and decoding JSON Web Tokens (JWT).
- **Poetry**: A tool for dependency management and packaging in Python.

## 💻 Getting Started

### Prerequisites

- Python 3.10+
- Poetry

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/your-repository.git
    cd your-repository
    ```

2.  Create and activate a virtual environment:
    - **Linux/Mac:**
      ```bash
      python3 -m venv .venv
      source .venv/bin/activate
      ```
    - **Windows:**
      ```bash
      python -m venv .venv
      .venv\Scripts\activate
      ```

3.  Install dependencies using Poetry:
    ```bash
    poetry install
    ```

## ⚡ Running the Project

1.  Start the server:
    ```bash
    fastapi dev car_api/app.py
    ```

2.  Access the API documentation at:
    [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)