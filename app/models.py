from pydantic import BaseModel, Field
from datetime import datetime
from typing import Dict, Any

class StringAnalysis(BaseModel):
    id: str
    value: str
    properties: Dict[str, Any]
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        from_attributes = True
