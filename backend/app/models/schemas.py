from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

class ResearchRequest(BaseModel):
    query: str = Field(..., min_length=3, max_length=500)
    complexity: str = Field("medium", pattern="^(low|medium|high)$")
    
    class Config:
        json_schema_extra = {
            "example": {"query": "Impact of AI in Healthcare", "complexity": "high"}
        }

class ResearchResponse(BaseModel):
    task_id: str
    status: str
    query: str
    created_at: str

class TaskStatus(BaseModel):
    task_id: str
    status: str
    progress: int
    current_agent: Optional[str] = None
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None