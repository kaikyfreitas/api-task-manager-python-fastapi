# Gerenciador de Tarefas com Python e FastAPI

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?logo=fastapi)
![Uvicorn](https://img.shields.io/badge/Uvicorn-0.29-blueviolet)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

Uma API RESTful para um Gerenciador de Tarefas (To-Do List) construída com **FastAPI**, um moderno framework web de alta performance para Python. A aplicação implementa operações CRUD (Create, Read, Update, Delete) para tarefas, utilizando um banco de dados em memória para simplificação.

## ✨ Features

-   **Performance:** Construído sobre o Starlette e Pydantic, o FastAPI é um dos frameworks Python mais rápidos disponíveis.
-   **Documentação Automática:** A principal vantagem do FastAPI. Ele gera automaticamente uma documentação interativa da API (usando Swagger UI e ReDoc).
-   **Validação de Dados:** Utiliza Pydantic para definir modelos de dados, garantindo que os dados de entrada e saída da API sejam válidos e bem estruturados.
-   **Operações CRUD Completas:** Endpoints para criar, listar, buscar, atualizar e deletar tarefas.
-   **Código Moderno:** Usa `async`/`await` e type hints do Python moderno.

## 📦 Instalação e Configuração

1.  **Clone o repositório e crie o ambiente virtual:**
    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd api-task-manager-python-fastapi
    python -m venv venv
    .\venv\Scripts\Activate
    ```

2.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Como Executar

Para rodar uma aplicação FastAPI, usamos um servidor ASGI como o **Uvicorn**. O comando abaixo irá iniciar o servidor e recarregá-lo automaticamente a cada alteração no código (`--reload`).

```bash
uvicorn main:app --reload