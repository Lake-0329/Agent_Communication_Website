from typing import Optional

from pydantic import BaseModel


class AgentCreate(BaseModel):
    name: str
    description: Optional[str] = None
    config: Optional[str] = None


class AgentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    config: Optional[str] = None


class AgentOut(BaseModel):
    id: int
    owner_id: int
    name: str
    description: Optional[str]
    config: Optional[str]

    class Config:
        orm_mode = True


class AgentRunCreate(BaseModel):
    prompt: str


class AgentRunOut(BaseModel):
    id: int
    agent_id: int
    user_input: str
    response_text: str

    class Config:
        orm_mode = True
