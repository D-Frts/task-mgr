# Task Manager

A task management REST API built with Python and FastAPI, developed as a hands-on learning project focused on backend development, database integration, data validation, and software architecture.

The project explores modern Python backend technologies through practical implementation, covering database modeling, ORM-based persistence, data validation, database migrations, REST API development, and automated testing.

## 🎯 Project Goals

The main objective is to develop practical backend engineering skills by building and continuously evolving a real application.

Learning objectives:

- Understand relational database modeling and persistence.
- Implement ORM-based database interactions.
- Define and validate data structures using Pydantic.
- Manage database schema evolution with Alembic.
- Develop RESTful APIs using FastAPI.
- Apply separation of concerns and layered architecture.
- Implement dependency injection and database session management.
- Develop automated API tests.
- Explore software engineering best practices.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12+ | Main programming language |
| FastAPI | REST API development |
| SQLAlchemy 2.x | ORM and database interaction |
| Pydantic 2.x | Data validation and serialization |
| SQLite | Relational database |
| Alembic | Database migrations |
| Pytest | Automated testing |
| HTTPX / TestClient | API testing |
| Uvicorn | ASGI server |
| uv | Python package and project management |

## ⚙️ Features & Implementation

### REST API

The application provides RESTful endpoints for task management, supporting CRUD operations.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks` | Create a new task |
| GET | `/tasks` | Retrieve all tasks |
| GET | `/tasks/{task_id}` | Retrieve a task by ID |
| PATCH | `/tasks/{task_id}` | Partially update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

Additional API characteristics:

- Request and response validation.
- HTTP status code handling.
- Dependency injection for database sessions.
- Automatic API documentation through FastAPI.

### Database Integration

SQLAlchemy is used for ORM-based database operations.

Current implementation includes:

- SQLite database configuration.
- SQLAlchemy engine and session factory.
- Declarative base class.
- ORM model definition.
- Database session management.
- CRUD operations through the service layer.

The current `Task` model contains:

| Attribute | Type | Description |
|---|---|---|
| `id` | Integer | Primary key with auto-increment |
| `title` | String | Task title |
| `description` | String | Optional task description |
| `priority` | String | Task priority (`low`, `medium`, `high`) |
| `completed` | Boolean | Task completion status |

### Data Validation

Pydantic schemas are used to define request and response structures.

Current schemas:

- **TaskCreate:** Defines the structure and validation rules for task creation.
- **TaskResponse:** Defines the API response structure and supports ORM attribute validation.
- **TaskUpdate:** Defines optional fields for partial task updates.

Validation rules include:

- Minimum and maximum title length.
- Description length restrictions.
- Allowed priority values.
- Automatic whitespace removal from titles.
- Validation of optional fields during updates.

### Service Layer

Business operations are separated from HTTP endpoint definitions.

The service layer is responsible for database interactions and task operations, keeping API endpoints focused on request handling, dependency injection, and HTTP responses.

Current operations:

- Create tasks.
- List tasks.
- Retrieve tasks by ID.
- Retrieve tasks by title (service-level operation).
- Update tasks.
- Delete tasks.

### Database Migrations

Alembic is configured to manage database schema evolution.

The migration environment is integrated with SQLAlchemy model metadata, enabling schema inspection and autogeneration support.

### Automated Testing

Pytest and FastAPI TestClient are used to validate API behavior.

Current tests cover:

- Task creation and retrieval.
- Handling of non-existent tasks.
- Partial task updates.
- Task deletion.
- HTTP status code validation.
- Response data validation.

Tests use an isolated in-memory SQLite database, avoiding modifications to the development database.

## 📁 Project Structure

```text
task-mgr/
├── alembic/
│   ├── versions/          # Database migration revisions
│   └── env.py             # Alembic environment configuration
├── src/
│   └── task_mgr/
│       ├── __init__.py
│       ├── api.py         # FastAPI application and endpoints
│       ├── database.py    # Database engine, session and Base
│       ├── models.py      # SQLAlchemy ORM models
│       ├── schemas.py     # Pydantic schemas and validation
│       └── service.py    # Application service layer
├── tests/
│   ├── conftest.py        # Test fixtures and database configuration
│   └── test_api.py        # API endpoint tests
├── .gitignore
├── .python-version
├── alembic.ini            # Alembic configuration
├── pyproject.toml         # Project configuration and dependencies
├── uv.lock                # Dependency lockfile
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- uv package manager

### Installation

Clone the repository:

```bash
git clone https://github.com/D-Frts/task-mgr.git
cd task-mgr
```

Install project dependencies:

```bash
uv sync
```

### Running the Application

The project uses FastAPI CLI with its entrypoint configured in `pyproject.toml`.

**Development mode:**

```bash
uv run fastapi dev
```

Starts the application with automatic reload enabled.

**Normal execution:**

```bash
uv run fastapi run
```

Starts the application without automatic reload.

### API Documentation

Once the application is running, interactive documentation is available at:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Running Tests

Execute the complete test suite:

```bash
uv run pytest
```

Verbose output:

```bash
uv run pytest -v
```

Stop execution after the first failure:

```bash
uv run pytest -x
```

## 🗄️ Database Migrations

Database schema changes are managed through Alembic.

Generate a new migration:

```bash
uv run alembic revision --autogenerate -m "migration description"
```

Apply migrations:

```bash
uv run alembic upgrade head
```

Rollback the latest migration:

```bash
uv run alembic downgrade -1
```

Check the current database revision:

```bash
uv run alembic current
```

## 📚 Learning Roadmap

The project will continue evolving as new backend concepts and technologies are explored.

- [x] Python project initialization and package configuration.
- [x] Dependency management with uv.
- [x] SQLAlchemy ORM integration.
- [x] SQLite database configuration.
- [x] Initial database model implementation.
- [x] Pydantic schema definitions and validation.
- [x] Alembic configuration and model metadata integration.
- [x] FastAPI integration.
- [x] RESTful API implementation.
- [x] Task CRUD operations.
- [x] Service layer implementation.
- [x] Database session dependency injection.
- [x] Automated API tests with Pytest and TestClient.
- [ ] Expand automated test coverage.
- [ ] Implement dedicated unit tests for the service layer.
- [ ] Improve database configuration and environment management.
- [ ] Refine exception handling and application architecture.
- [ ] Improve database model and schema consistency.
- [ ] Explore authentication and authorization.
- [ ] Implement API versioning.
- [ ] Containerize the application with Docker.
- [ ] Introduce continuous integration with GitHub Actions.

This roadmap is intentionally flexible and will evolve as new learning objectives emerge.

## 💡 Project Philosophy

This is a learning-oriented project focused on understanding backend technologies through practical implementation.

The development process prioritizes experimentation, architectural understanding, and applying software engineering principles rather than delivering a feature-complete product.

The codebase is expected to evolve incrementally, introducing new concepts and improving existing implementations as knowledge grows.