import pytest
from sqlalchemy import StaticPool, create_engine
from sqlalchemy.orm import sessionmaker, Session
from task_mgr.database import Base


@pytest.fixture() # @pytest.fixture decorator para indicar que esta função é um fixture do pytest
def db_session() -> Session:  # pyright: ignore[reportInvalidTypeForm]
    # Configuração do banco de dados em memória para testes
    engine = create_engine("sqlite:///:memory:", 
                           connect_args={"check_same_thread": False}, 
                           poolclass=StaticPool) # Engine de banco de dados SQLite em memória para testes
    Base.metadata.create_all(bind=engine) # Cria todas as tabelas do banco de dados definidas no modelo Base
    TestingSessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False) # Cria uma fábrica de sessões de banco de dados usando a conexão criada
    session = TestingSessionLocal() # Cria uma sessão de banco de dados usando a fábrica de sessões criada

    try:
        yield session # Fornece a sessão de banco de dados para os testes
    finally:
        session.close() # Fecha a sessão de banco de dados
        Base.metadata.drop_all(bind=engine) # Remove todas as tabelas do banco de dados após os testes

          
    