from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.security import get_current_user, get_db
from app.crud.social import create_comment, create_post, list_comments, list_posts
from app.schemas.social import CommentCreate, CommentOut, PostCreate, PostOut

router = APIRouter()

@router.post("/posts", response_model=PostOut)
def create_new_post(post_in: PostCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return create_post(db, current_user.id, post_in)

@router.get("/posts", response_model=list[PostOut])
def get_posts(db: Session = Depends(get_db)):
    return list_posts(db)

@router.post("/posts/{post_id}/comments", response_model=CommentOut)
def add_comment(post_id: int, comment_in: CommentCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    return create_comment(db, current_user.id, post_id, comment_in)

@router.get("/posts/{post_id}/comments", response_model=list[CommentOut])
def get_post_comments(post_id: int, db: Session = Depends(get_db)):
    return list_comments(db, post_id)
