# Task Manager

A simple task management application built with Python, created as a hands-on learning project focused on backend development, data modeling, database integration, and API development.

The project serves as a practical environment for exploring and applying Python backend technologies, gradually evolving from a basic application into a RESTful API.

## 🎯 Project Goals

The main goal is to develop practical knowledge of backend development through a real, continuously evolving project.

Key learning objectives:

- Understand database modeling and relational data management.
- Implement ORM-based database interactions.
- Validate and serialize application data.
- Manage database schema changes through migrations.
- Apply software development best practices.
- Develop automated tests.
- Explore REST API development and backend architecture.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [Python](https://www.python.org/) | Main programming language |
| [SQLAlchemy](https://www.sqlalchemy.org/) | ORM and database interaction |
| [Pydantic](https://docs.pydantic.dev/) | Data validation and serialization |
| [Alembic](https://alembic.sqlalchemy.org/) | Database migrations |
| [SQLite](https://www.sqlite.org/) | Relational database |
| [Pytest](https://docs.pytest.org/) | Automated testing |
| [uv](https://docs.astral.sh/uv/) | Python package and project management |

Additional technologies will be introduced as the project evolves.

## 📁 Project Structure

```text
task-mgr/
├── alembic/             # Database migrations
├── src/
│   └── task_mgr/        # Application source code
├── tests/               # Automated tests
├── .gitignore
├── .python-version
├── alembic.ini          # Alembic configuration
├── pyproject.toml       # Project configuration and dependencies
├── uv.lock              # Dependency lockfile
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.12 or higher
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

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

```bash
uv run task-mgr
```

### Running Tests

```bash
uv run pytest
```

## 📚 Learning Roadmap

The project will evolve incrementally as new technologies and concepts are explored.

- [x] Initial Python project setup.
- [x] SQLAlchemy integration.
- [x] Pydantic integration.
- [x] Alembic configuration.
- [ ] Improve database modeling and relationships.
- [ ] Expand automated test coverage.
- [ ] Refine application architecture and separation of concerns.
- [ ] Implement a RESTful API using FastAPI.
- [ ] Implement API documentation and request validation.
- [ ] Explore authentication and authorization.
- [ ] Containerize the application with Docker.

This roadmap is intentionally flexible and may change as new learning objectives emerge.

## 💡 Project Philosophy

This is primarily a learning-oriented project.

Rather than focusing on delivering a feature-complete product, the development process prioritizes understanding the technologies, experimenting with different approaches, and applying software engineering principles in practice.

The codebase is expected to evolve as knowledge grows, with each iteration introducing new concepts and improving previous implementations.

## 📄 License

This project is licensed under the MIT License.