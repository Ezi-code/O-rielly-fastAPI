"""Blog dependencies."""

from fastapi import Depends
from sqlalchemy.orm import Session

from blogs.models import BlogCommentReply, BlogComments
from blogs.resources import BlogCommentReplyRepo, BlogCommentRepo, BlogRepo
from blogs.services import PostCommentReplyService, PostCommentService, PostService
from core.database import get_db


def get_post_service(db: Session = Depends(get_db)) -> PostService:
	"""Dependency to get the PostService instance."""
	return PostService(BlogRepo(db))


def get_post_comment_service(db: Session = Depends(get_db)) -> PostCommentService:
	"""Dependency to get the PostCommentService instance."""
	return PostCommentService(BlogCommentRepo(BlogComments, db))


def get_post_comment_reply_service(
	db: Session = Depends(get_db),
) -> PostCommentReplyService:
	"""Dependency to get the PostCommentReplyService instance."""
	return PostCommentReplyService(BlogCommentReplyRepo(BlogCommentReply, db))
