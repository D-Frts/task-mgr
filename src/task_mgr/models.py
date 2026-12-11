from sqlalchemy import Boolean, String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str] = mapped_column(String(255), nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    priority: Mapped[str] = mapped_column(String(20), default="medium")

    task_list_id: Mapped[int] = mapped_column(ForeignKey("task_list.id", # Estabelece uma chave estrangeira para a tabela "task_list", permitindo que cada tarefa esteja associada a uma lista de tarefas específica. A opção ondelete="CASCADE" garante que, se uma lista de tarefas for excluída, todas as tarefas associadas a ela também serão removidas automaticamente do banco de dados.
                                                         ondelete="CASCADE"), # Define o comportamento de exclusão em cascata, garantindo que quando uma TaskList for excluída, todas as tarefas associadas a ela também sejam excluídas automaticamente do banco de dados.
                                                         nullable=False) # Indica que o campo task_list_id não pode ser nulo, ou seja, cada tarefa deve estar associada a uma lista de tarefas existente.
    task_list: Mapped["TaskList"] = relationship("TaskList",
                                                 back_populates="tasks")  # Faz referência ao atributo "tasks" na classe TaskList, estabelecendo a relação bidirecional entre Task e TaskList, permitindo que seja possível acessar a lista de tarefas associada a uma tarefa específica e vice-versa.
class TaskList(Base):
    __tablename__ = "task_list"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(50),default="Unamed List", nullable=False)
    tasks: Mapped[list["Task"]] = relationship("Task",
                                               back_populates="task_list", # Faz referência ao atributo "task_list" na classe Task, estabelecendo a relação bidirecional entre TaskList e Task
                                               cascade="all, delete-orphan", # Define o comportamento de exclusão em cascata, garantindo que quando uma TaskList for excluída, todas as tarefas associadas a ela também sejam excluídas
                                               passive_deletes=True) # Indica que a exclusão de uma TaskList não deve acionar a exclusão automática das tarefas associadas, permitindo que o banco de dados gerencie a integridade referencial.