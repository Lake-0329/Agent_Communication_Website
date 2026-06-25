from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import get_db, get_current_admin_user
from app.models.comment import Comment, ContentStatus as CommentStatus
from app.models.post import Post, ContentStatus as PostStatus
from app.models.user import User
from app.schemas.social import CommentOut, PostOut
from app.schemas.review import ModerationIn
from app.schemas.user import UserCreate, UserOut
from app.crud.user import create_user, get_user_by_email, get_user_by_username
from app.schemas.audit import AuditLogOut
from app.crud.audit import list_audit_logs, create_audit_log

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    return db.query(User).order_by(User.id.asc()).all()

@router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
    return {"detail": "User deleted"}


@router.post("/users", response_model=UserOut)
def create_user_admin(user_in: UserCreate, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    if get_user_by_username(db, user_in.username):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already taken")
    if get_user_by_email(db, user_in.email):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    return create_user(db, user_in)

@router.get("/audit")
def audit_queue(db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    posts = db.query(Post).filter(Post.status == PostStatus.pending).order_by(Post.created_at.desc()).all()
    comments = db.query(Comment).filter(Comment.status == CommentStatus.pending).order_by(Comment.created_at.desc()).all()
    return {"posts": posts, "comments": comments}


@router.get("/audit/logs", response_model=dict)
def audit_logs(page: int = 1, size: int = 20, q: str | None = None, target_type: str | None = None, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    items, total = list_audit_logs(db, page=page, size=size, q=q, target_type=target_type)
    return {"items": items, "total": total, "page": page, "size": size}

@router.post("/audit/posts/{post_id}", response_model=PostOut)
def moderate_post(post_id: int, payload: ModerationIn, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    post = db.query(Post).filter(Post.id == post_id).first()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Post not found")
    post.status = PostStatus(payload.status)
    db.commit()
    db.refresh(post)
    # record audit
    create_audit_log(db, actor_id=admin.id, action="moderate_post", target_type="post", target_id=post.id, detail=f"status={post.status}")
    return post

@router.post("/audit/comments/{comment_id}", response_model=CommentOut)
def moderate_comment(comment_id: int, payload: ModerationIn, db: Session = Depends(get_db), admin: User = Depends(get_current_admin_user)):
    comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not comment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    comment.status = CommentStatus(payload.status)
    db.commit()
    db.refresh(comment)
    create_audit_log(db, actor_id=admin.id, action="moderate_comment", target_type="comment", target_id=comment.id, detail=f"status={comment.status}")
    return comment
