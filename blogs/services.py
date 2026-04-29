"""Blog services - business logic layer."""

from typing import List
from uuid import UUID

from sqlalchemy.orm import Session

from core.exceptions import NotFoundError
from blogs.models import Post, PostComments, PostCommentReply
from blogs.schemas import PostCreateUpdate


class PostService:
    """Service for post-related operations."""

    def __init__(self):
        self.model = Post

    def get_by_id(self, db: Session, post_id: UUID) -> Post:
        """Get a post by ID."""
        post = db.query(Post).filter(Post.id == post_id).first()
        if not post:
            raise NotFoundError(detail="Post not found")
        return post

    def get_multi(
        self,
        db: Session,
        *,
        skip: int = 0,
        limit: int = 100,
    ) -> List[Post]:
        """Get multiple posts with pagination."""
        return (
            db.query(Post)
            .order_by(Post.created_at.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )

    def create(
        self, db: Session, post_in: PostCreateUpdate, author_id: UUID | None = None
    ) -> Post:
        """Create a new post."""
        post = Post(
            title=post_in.title,
            content=post_in.content,
            author_id=author_id,
        )
        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    def update(self, db: Session, post: Post, post_in: PostCreateUpdate) -> Post:
        """Update a post."""
        update_data = post_in.model_dump(exclude_unset=True)

        for field, value in update_data.items():
            setattr(post, field, value)

        db.add(post)
        db.commit()
        db.refresh(post)
        return post

    def delete(self, db: Session, post_id: UUID) -> None:
        """Delete a post."""
        post = self.get_by_id(db, post_id)
        db.delete(post)
        db.commit()


class PostCommentService:
    """Service for post comment related operations."""

    def __init__(self):
        self.model = PostComments

    def create_post_comment(
        self, db: Session, post_id: UUID, comment: str, author_id: UUID
    ):
        """create post comment."""
        post_comment = self.model(post_id=post_id, comment=comment, author=author_id)
        db.add(post_comment)
        db.commit()
        db.refresh(post_comment)
        return post_comment

    def get_post_comments(self, db: Session, post_id: UUID):
        """get post comments."""
        return db.query(self.model).filter(self.model.post_id == post_id).all()

    def update_post_comment(
        self, db: Session, post_id: UUID, comment_id: UUID, comment: str
    ):
        """update post comment."""

        post_comment = db.query(self.model).filter(self.model.id == comment_id).first()
        if post_comment:
            post_comment.comment = comment
            db.add(post_comment)
            db.commit()
            db.refresh(post_comment)
            return post_comment
        raise NotFoundError(detail="Post comment not found")

    def delete_post_comment(self, db: Session, post_id: UUID, comment_id: UUID):
        """delete post comment."""
        post_comment = db.query(self.model).filter(self.model.id == comment_id).first()
        if post_comment:
            db.delete(post_comment)
            db.commit()
            return True
        raise NotFoundError(detail="Post comment not found")


class PostCommentReplyService:
    """Service for post comment reply related operations."""

    def __init__(self):
        self.model = PostCommentReply

    def create_post_comment_reply(
        self, db: Session, comment_id: UUID, reply: str, author_id: UUID
    ):
        """create post comment reply."""
        post_comment_reply = self.model(
            comment_id=comment_id, reply=reply, author=author_id
        )
        db.add(post_comment_reply)
        db.commit()
        db.refresh(post_comment_reply)
        return post_comment_reply

    def get_post_comment_reply(self, db: Session, comment_id: UUID):
        """get post comments by id."""
        return db.query(self.model).filter(self.model.comment_id == comment_id).all()

    def update_post_comment_reply(
        self, db: Session, reply_id: UUID, reply: str, author_id: UUID
    ):
        """update post comment reply."""
        post_comment_reply = (
            db.query(self.model).filter(self.model.id == reply_id).first()
        )
        if post_comment_reply and post_comment_reply.author == author_id:
            post_comment_reply.reply = reply
            db.add(post_comment_reply)
            db.commit()
            db.refresh(post_comment_reply)
            return post_comment_reply
        raise NotFoundError(detail="Post comment reply not found")

    def delete_post_comment_reply(self, db: Session, reply_id: UUID, author_id: UUID):
        """delete post comment reply."""
        post_comment_reply = (
            db.query(self.model).filter(self.model.id == reply_id).first()
        )
        if post_comment_reply and post_comment_reply.author == author_id:
            db.delete(post_comment_reply)
            db.commit()
            return True
        return NotFoundError(detail="Post comment reply not found")
