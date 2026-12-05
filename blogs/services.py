"""Blog services - business logic layer."""

from uuid import UUID

from sqlalchemy.orm import Session

from blogs.models import Blog
from blogs.schemas import (
    PostCreate,
    PostCommentCreate,
    PostCommentUpdate,
    PostCommentReplyCreate,
    PostCommentReply,
    PostUpdate,
)
from .resources import BlogRepo, BlogCommentRepo, BlogCommentReplyRepo


class PostService:
    """Service for post-related operations."""

    def __init__(self, blog_repo: BlogRepo):
        self.blog_repo = blog_repo

    def get_by_id(self, post_id: UUID) -> Blog | None:
        """Get a post by ID."""
        return self.blog_repo.get(post_id)

    def get_multi(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> list[Blog]:
        """Get multiple posts with pagination."""
        return self.blog_repo.get_all_blogs(skip, limit)

    def create(
        self, db: Session, post_in: PostCreate, author_id: UUID | None = None
    ) -> Blog:
        """Create a new post."""
        post = self.blog_repo.create(post_in)
        db.add(post)
        db.flush()
        db.refresh(post)
        return post

    def update(self, data: PostUpdate) -> Blog:
        """Update a post."""
        update_data = data.model_dump(exclude_unset=True)
        blog = self.blog_repo.update(update_data)
        return blog

    def delete(self, db: Session, post_id: UUID) -> None:
        """Delete a post."""
        return self.blog_repo.delete(post_id)


class PostCommentService:
    """Service for post comment related operations."""

    def __init__(self, comment_repo: BlogCommentRepo):
        self.comment_repo = comment_repo

    def create_post_comment(self, data: PostCommentCreate):
        """create post comment."""
        post_comment = self.comment_repo.create(data)
        post_comment.flush()
        return post_comment

    def get_post_comments(self, db: Session, post_id: UUID):
        """get post comments."""
        return self.comment_repo.get(post_id)

    def update_post_comment(self, data: PostCommentUpdate):
        """update post comment."""
        update_data = data.model_dump(exclude_unset=True)
        post_comment = self.comment_repo.update(update_data)
        return post_comment

    def delete_post_comment(self, db: Session, post_id: UUID, comment_id: UUID) -> bool:
        """delete post comment."""
        post_comment = self.comment_repo.get(comment_id)
        if post_comment and post_comment.post_id == post_id:
            self.comment_repo.delete(comment_id)
            return True
        return False


class PostCommentReplyService:
    """Service for post comment reply related operations."""

    def __init__(self, comment_reply_repo: BlogCommentReplyRepo):
        self.comment_reply_repo = comment_reply_repo

    def create_post_comment_reply(self, data: PostCommentReplyCreate):
        """create post comment reply."""
        post_comment_reply = self.comment_reply_repo.create(data)
        post_comment_reply.flush()
        post_comment_reply.refresh()
        return post_comment_reply

    def get_post_comment_reply(self, db: Session, comment_id: UUID):
        """get post comments by id."""
        return self.comment_reply_repo.get(comment_id)

    def update_post_comment_reply(self, data: PostCommentReply):
        """update post comment reply."""
        update_data = data.model_dump(exclude_unset=True)
        post_comment_reply = self.comment_reply_repo.update(update_data)
        if post_comment_reply and post_comment_reply.author == update_data.get(
            "author_id"
        ):
            post_comment_reply.reply = update_data.get("reply")
            post_comment_reply.flush()
            post_comment_reply.refresh()
        return post_comment_reply

    def delete_post_comment_reply(self, reply_id: UUID, author_id: UUID):
        """delete post comment reply."""
        post_comment_reply = self.comment_reply_repo.get(reply_id)
        if post_comment_reply and post_comment_reply.author == author_id:
            self.comment_reply_repo.delete(reply_id)
            return True
        return False
