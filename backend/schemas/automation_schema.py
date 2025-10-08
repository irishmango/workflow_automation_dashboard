from pydantic import BaseModel
from typing import Any, Optional

class AutomationCreate(BaseModel):
    name: str
    trigger: str
    action: str
    config: Optional[Any] = None

class AutomationOut(BaseModel):
    id: int
    name: str
    trigger: str
    action: str
    config: Optional[Any] = None

    class Config:
        orm_mode = True