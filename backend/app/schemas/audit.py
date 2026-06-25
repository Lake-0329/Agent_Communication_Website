from pydantic import BaseModel
from datetime import datetime


class AuditLogOut(BaseModel):
    id: int
    actor_id: int | None
    action: str
    target_type: str | None
    target_id: int | None
    detail: str | None
    created_at: datetime

    class Config:
        orm_mode = True
