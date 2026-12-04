from blogs.model_enums import BlogStatus
from core.resources import BaseRepo
from blogs.models import Blog
from sqlalchemy.orm import Session


class BlogRepo(BaseRepo):
    def __init__(self, db: Session):
        super().__init__(Blog, db)

    def get_all_blogs(self, skip, limit) -> list[Blog]:
        qs = self.db.query(Blog).where(Blog.status == BlogStatus.PUBLISHED)
        result = qs.offset(skip).limit(limit).order_by(Blog.created_at.desc())
        return list(result.scalar().all())
