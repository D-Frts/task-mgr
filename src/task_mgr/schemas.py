from pydantic import BaseModel, ConfigDict, Field, field_validator

class TaskCreate(BaseModel):
    
    title: str = Field(min_length=3, max_length=120)
    description: str | None = Field(None, max_length=500)
    completed: bool = False
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    
    @field_validator("title") # Validador de campo para o título da tarefa
    @classmethod # Indica que o método é um método de classe, permitindo que ele seja chamado na classe em vez de em uma instância específica
    def strip_title(cls, value: str) -> str:
        striped_value = value.strip()
        if len(striped_value) < 3:
            raise ValueError("Title must have at least 3 characters after stripping whitespace")
        return striped_value
    
class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    description: str | None
    completed: bool
    priority: str
    
class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=3, max_length=120)
    description: str | None = Field(None, max_length=500)
    completed: bool | None = None
    priority: str | None = Field(None, pattern="^(low|medium|high)$")
    
    @field_validator("title")
    @classmethod
    def strip_optional_title(cls, value: str | None) -> str | None:
        if value is None:
            return None
        striped_value = value.strip()
        if len(striped_value) < 3:
            raise ValueError("Title must have at least 3 characters after stripping whitespace")
        return striped_value
