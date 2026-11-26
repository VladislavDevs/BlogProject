from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.api.deps import get_db, get_current_user
from app.models.user import User
from app.models.post import Post
from app.schemas.post import PostCreate, PostUpdate, PostResponse, CommentCreate, CommentResponse
from app.crud.crud_post import (
    create_post, get_posts, update_post, delete_post,
    create_comment, get_comments_by_post, delete_comment
)

router = APIRouter()

@router.get("/", response_model=List[PostResponse])
def read_posts(
    author_id: Optional[int] = Query(None),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return get_posts(db, author_id=author_id, search=search)

@router.post("/", response_model=PostResponse)
def add_post(post: PostCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_post(db, post, current_user.id)

@router.put("/{post_id}", response_model=PostResponse)
def edit_post(post_id: int, post: PostUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if not db_post:
        raise HTTPException(status_code=404, detail="Post not found")
    if db_post.author_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return update_post(db, post_id, post, current_user.id)

# НОВОЕ: Удаление поста
@router.delete("/{post_id}", status_code=204)
def remove_post(post_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not delete_post(db, post_id, current_user.id):
        raise HTTPException(status_code=404, detail="Post not found or not authorized")
    return None

# НОВОЕ: Комментарии
@router.post("/{post_id}/comments", response_model=CommentResponse)
def add_comment(post_id: int, comment: CommentCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_comment(db, post_id, comment, current_user.id)

@router.get("/{post_id}/comments", response_model=List[CommentResponse])
def read_comments(post_id: int, db: Session = Depends(get_db)):
    return get_comments_by_post(db, post_id)

@router.delete("/comments/{comment_id}", status_code=204)
def remove_comment(comment_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if not delete_comment(db, comment_id, current_user.id):
        raise HTTPException(status_code=404, detail="Comment not found or not authorized")
    return None