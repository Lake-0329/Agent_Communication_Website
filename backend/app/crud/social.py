from sqlalchemy.orm import Session

from app.models.comment import Comment, ContentStatus as CommentStatus
from app.models.post import Post, ContentStatus as PostStatus
from app.schemas.social import CommentCreate, PostCreate


def create_post(db: Session, owner_id: int, post_in: PostCreate) -> Post:
    post = Post(owner_id=owner_id, content=post_in.content)
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


def list_posts(db: Session):
    return db.query(Post).filter(Post.status == PostStatus.approved).order_by(Post.created_at.desc()).all()


def create_comment(db: Session, owner_id: int, post_id: int, comment_in: CommentCreate) -> Comment:
    comment = Comment(owner_id=owner_id, post_id=post_id, content=comment_in.content)
    db.add(comment)
    db.commit()
    db.refresh(comment)
    return comment


def list_comments(db: Session, post_id: int):
    return db.query(Comment).filter(Comment.post_id == post_id, Comment.status == CommentStatus.approved).order_by(Comment.created_at.asc()).all()
