from enum import Enum
from pydantic import BaseModel


class ReviewStatus(str, Enum):
    approved = "approved"
    rejected = "rejected"


class ModerationIn(BaseModel):
    status: ReviewStatus
    note: str | None = None
