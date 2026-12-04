from pydantic import BaseModel, ConfigDict, Field

class TaskCreate(BaseModel):
    
    title: str = Field(min_length=3, max_length=120)
    description: str | None = Field(None, max_length=500)
    completed: bool = False
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")
    
class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    title: str
    description: str | None
    completed: bool
    priority: str