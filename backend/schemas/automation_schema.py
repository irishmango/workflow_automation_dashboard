from pydantic import BaseModel
from typing import Any, Optional

class AutomationCreate(BaseModel):
    name: str
    trigger: str
    action: str
    config: dict
    schedule_cron: str | None = None  # e.g. "*/1 * * * *" for every minute
    enabled: bool = True

class AutomationOut(BaseModel):
    id: int
    name: str
    trigger: str
    action: str
    config: Optional[Any] = None

    class Config:
        orm_mode = True