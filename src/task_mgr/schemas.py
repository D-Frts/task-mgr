from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    title: str = Field(min_length=3, max_length=120)
    description: str | None = Field(None, max_length=500)
    completed: bool = False
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    task_list_id: int = Field(..., gt=0)  # Adicionando validação para garantir que o ID da lista de tarefas seja maior que zero

    @field_validator("title")  # Validador de campo para o título da tarefa
    @classmethod  # Indica que o método é um método de classe, permitindo que ele seja chamado na classe em vez de em uma instância específica
    def strip_title(cls, value: str) -> str:
        striped_value = value.strip()
        if len(striped_value) < 3:
            raise ValueError("Title must have at least 3 characters after stripping whitespace")
        return striped_value


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True) # Permite que o modelo seja criado a partir de atributos de um objeto, em vez de apenas dicionários, facilitando a conversão de objetos ORM para modelos Pydantic.

    id: int
    title: str
    description: str | None
    completed: bool
    priority: str
    task_list_id: int  # Adicionando o campo task_list_id na resposta da tarefa


class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=3, max_length=120)
    description: str | None = Field(None, max_length=500)
    completed: bool | None = None
    priority: str | None = Field(None, pattern="^(low|medium|high)$")
    task_list_id: int | None = Field(None, gt=0)  # Adicionando validação para garantir que o ID da lista de tarefas seja maior que zero, caso seja fornecido

    @field_validator("title")
    @classmethod
    def strip_optional_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        striped_value = value.strip()
        if len(striped_value) < 3:
            raise ValueError("Title must have at least 3 characters after stripping whitespace")
        return striped_value

class TaskListCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)

    @field_validator("name")
    @classmethod
    def strip_name(cls, value: str) -> str:
        striped_value = value.strip()
        if len(striped_value) < 3:
            raise ValueError("Name must have at least 3 characters after stripping whitespace")
        return striped_value
    
class TaskListResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    
class TaskListUpdate(BaseModel):
    name: str | None = Field(None, min_length=3, max_length=50)