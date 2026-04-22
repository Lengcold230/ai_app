from pydantic import BaseModel
from datetime import datetime

class FortuneResponse(BaseModel):
    id: int
    result: str
    poem: str
    details: str
    created_at: datetime

    class Config:
        from_attributes = True
