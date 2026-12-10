from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from task_mgr.settings import settings

# Database settings do pydantic_settings
DB_URL = settings.database_url
# Argumentos para SQLite engine
sqlite_args = {"check_same_thread": False} if DB_URL.startswith("sqlite") else {}

engine = create_engine(DB_URL, connect_args=sqlite_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass
