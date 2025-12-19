# MiniTaskApi

A simple and efficient Task Management API built with **FastAPI**. This project demonstrates the capabilities of FastAPI for building modern, high-performance web APIs.

## Features

- **Create Tasks**: Add new tasks with a title and optional description.
- **List Tasks**: Retrieve a list of all current tasks.
- **Complete Tasks**: Mark specific tasks as completed.
- **In-Memory Storage**: Uses a Python list for temporary data storage (resets on restart).
- **Auto-Documentation**: Interactive API documentation via Swagger UI.

## Project Structure

```
MiniTaskApi/
├── app/
│   ├── __init__.py
│   ├── main.py       # Application entry point
│   ├── models.py     # Pydantic data models
│   └── routes.py     # API route handlers
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup & Installation

1.  **Clone the repository** (if applicable):
    ```bash
    git clone <repository-url>
    cd MiniTaskApi
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv .venv
    ```

3.  **Activate the Virtual Environment**:
    - Windows (PowerShell):
        ```powershell
        .\.venv\Scripts\Activate.ps1
        ```
    - macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

4.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application

Start the development server with hot-reloading enabled:

```bash
uvicorn app.main:app --reload
```

The server will start at `http://127.0.0.1:8000`.

## API Documentation

FastAPI automatically generates interactive API documentation. Once the server is running, visit:

- **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

## API Endpoints

- `POST /tasks`: Create a new task.
- `GET /tasks`: List all tasks.
- `PUT /tasks/{task_id}`: Mark a task as completed.


This is very extremely really important and obviously clearly useful.

