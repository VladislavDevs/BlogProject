from sqlalchemy.orm import Session
from app.models.post import Post
from app.models.history import PostHistory
from app.models.comment import Comment
from app.schemas.post import PostCreate, PostUpdate, CommentCreate


def create_post(db: Session, post: PostCreate, user_id: int):
    db_post = Post(title=post.title, content=post.content, author_id=user_id)
    db.add(db_post)
    db.commit()
    db.refresh(db_post)
    return db_post


def get_posts(db: Session, author_id: int = None, search: str = None):
    query = db.query(Post)
    if author_id:
        query = query.filter(Post.author_id == author_id)
    if search:
        query = query.filter(Post.title.contains(search) | Post.content.contains(search))
    return query.all()


def update_post(db: Session, post_id: int, post_data: PostUpdate, user_id: int):
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if not db_post:
        return None

    history = PostHistory(
        post_id=db_post.id, title=db_post.title,
        content=db_post.content, changed_by=user_id
    )
    db.add(history)

    db_post.title = post_data.title
    db_post.content = post_data.content
    db.commit()
    db.refresh(db_post)
    return db_post

def delete_post(db: Session, post_id: int, user_id: int):
    db_post = db.query(Post).filter(Post.id == post_id).first()
    if not db_post or db_post.author_id != user_id:
        return False
    db.delete(db_post)
    db.commit()
    return True

def create_comment(db: Session, post_id: int, comment: CommentCreate, user_id: int):
    db_comment = Comment(content=comment.content, post_id=post_id, author_id=user_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def get_comments_by_post(db: Session, post_id: int):
    return db.query(Comment).filter(Comment.post_id == post_id).all()


def delete_comment(db: Session, comment_id: int, user_id: int):
    db_comment = db.query(Comment).filter(Comment.id == comment_id).first()
    if not db_comment or db_comment.author_id != user_id:
        return False
    db.delete(db_comment)
    db.commit()
    return True