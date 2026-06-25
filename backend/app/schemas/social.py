from pydantic import BaseModel


class PostCreate(BaseModel):
    content: str


class PostOut(BaseModel):
    id: int
    owner_id: int
    content: str
    status: str
    created_at: str

    class Config:
        orm_mode = True


class CommentCreate(BaseModel):
    content: str


class CommentOut(BaseModel):
    id: int
    post_id: int
    owner_id: int
    content: str
    status: str
    created_at: str

    class Config:
        orm_mode = True
