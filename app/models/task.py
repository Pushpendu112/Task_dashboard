from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class TaskBase(BaseModel):
    Title: str = Field(..., description="Task title")
    Description: Optional[str] = Field(None, description="Task description")
    Due_Date: str = Field(..., description="Task due date (ISO format)")
    Status: str = Field(..., description="Task status")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    Title: Optional[str] = None
    Description: Optional[str] = None
    Due_Date: Optional[str] = None
    Status: Optional[str] = None

class TaskResponse(TaskBase):
    Id: int
    Created_At: str
    
    class Config:
        from_attributes = True

class PriorityResponse(BaseModel):
    task_id: int
    priority_score: int = Field(..., ge=1, le=5, description="Priority score from 1 (highest) to 5 (lowest)")
    reasoning: Optional[str] = None

