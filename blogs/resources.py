from blogs.model_enums import BlogStatus
from core.resources import BaseRepo
from blogs.models import Blog, BlogComments, BlogCommentReply
from sqlalchemy.orm import Session


class BlogRepo(BaseRepo):
    def __init__(self, db: Session):
        super().__init__(Blog, db)

    def get_all_blogs(self, skip, limit) -> list[Blog]:
        qs = self.db.query(Blog).where(Blog.status == BlogStatus.PUBLISHED)
        result = qs.offset(skip).limit(limit).order_by(Blog.created_at.desc())
        return list(result.scalar().all())

    def update(self, data: dict):
        for k, v in data.items():
            setattr(self.model, k, v)
        self.db.add(self.model)
        self.db.flush()
        self.db.refresh(self.model)
        return self.model


class BlogCommentRepo(BaseRepo):
    def __init__(self, model: BlogComments, db: Session):
        super().__init__(model, db)

    def update(self, data: dict):
        for k, v in data.items():
            setattr(self.model, k, v)
        self.db.add(self.model)
        self.db.flush()
        self.db.refresh(self.model)
        return self.model


class BlogCommentReplyRepo(BaseRepo):
    def __init__(self, model: BlogCommentReply, db: Session):
        super().__init__(model, db)

    def update(self, data: dict):
        """Update a comment reply."""
        for k, v in data.items():
            setattr(self.model, k, v)
        self.db.add(self.model)
        self.db.flush()
        self.db.refresh(self.model)
        return self.model

    def get_comment_replies(self, comment_id: str):
        """Get all replies for a specific comment."""
        qs = self.db.query(BlogCommentReply).where(
            BlogCommentReply.comment_id == comment_id
        )
        result = qs.order_by(BlogCommentReply.created_at.desc())
        return list(result.scalar().all())

    def get_user_comment_replies(self, comment_id: str, user_id: str):
        """Get all replies for a specific comment by a specific user."""
        qs = self.db.query(BlogCommentReply).where(
            BlogCommentReply.comment_id == comment_id,
            BlogCommentReply.author == user_id,
        )
        result = qs.order_by(BlogCommentReply.created_at.desc())
        return list(result.scalar().all())
