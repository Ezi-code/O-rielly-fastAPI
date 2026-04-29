"""Blog routes - API endpoints."""

from typing import List
from uuid import UUID

from fastapi import APIRouter, Depends, Response, status, Body
from sqlalchemy.orm import Session

from blogs.schemas import (
    Post,
    PostCreateUpdate,
    PostComment,
    PostCommentReply,
    PostCommentCreate,
    PostCommentReplyCreate,
)
from blogs.services import PostService, PostCommentReplyService, PostCommentService
from settings.database import get_db
from users.dependencies import get_current_user

router = APIRouter(tags=["blogs"], prefix="/blogs")
post_service = PostService()
post_comment_service = PostCommentService()
post_comment_reply_service = PostCommentReplyService()


@router.get("/posts", response_model=List[Post], status_code=status.HTTP_200_OK)
async def get_posts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    """Get all posts with pagination."""
    return post_service.get_multi(db, skip=skip, limit=limit)


@router.post(
    "/posts",
    status_code=status.HTTP_201_CREATED,
    response_model=Post,
)
async def create_post(
    post_in: PostCreateUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Create a new post (authentication required)."""
    return post_service.create(db, post_in=post_in, author_id=current_user.get("sub"))


@router.get("/posts/{post_id}", response_model=Post, status_code=status.HTTP_200_OK)
async def get_post(post_id: UUID, db: Session = Depends(get_db)):
    """Get a single post by ID."""
    return post_service.get_by_id(db, post_id=post_id)


@router.patch(
    "/posts/{post_id}",
    response_model=Post,
    status_code=status.HTTP_200_OK,
)
async def update_post(
    post_id: UUID,
    post_in: PostCreateUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Update a post (authentication required)."""
    post = post_service.get_by_id(db, post_id=post_id)
    return post_service.update(db, post=post, post_in=post_in)


@router.delete(
    "/posts/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_post(
    post_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """Delete a post (authentication required)."""
    post_service.delete(db, post_id=post_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# post comment routes


@router.get("/posts/{post_id}/comments")
async def get_post_comments(
    post_id: UUID, db: Session = Depends(get_db), current_user=Depends(get_current_user)
):
    """get post comments."""
    return post_comment_service.get_post_comments(db, post_id=post_id)


@router.post("/posts/{post_id}/comments")
async def create_post_comment(
    post_id: UUID,
    db: Session = Depends(get_db),
    comment: PostCommentCreate = Body(),
    current_user=Depends(get_current_user),
):
    """create post comment."""
    return post_comment_service.create_post_comment(
        db, post_id=post_id, comment=comment.comment, author_id=current_user.get("sub")
    )


@router.patch("/posts/{post_id}/comments/{comment_id}")
async def update_post_comment(
    post_id: UUID,
    comment_id: UUID,
    comment: PostComment = Body(),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """update post comment."""
    return post_comment_service.update_post_comment(
        db, post_id=post_id, comment_id=comment_id, comment=comment.comment
    )


@router.delete("/posts/{post_id}/comments/{comment_id}")
async def delete_post_comment(
    post_id: UUID,
    comment_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """delete post comment."""
    return post_comment_service.delete_post_comment(
        db, post_id=post_id, comment_id=comment_id
    )


# post comment replies


@router.get("/posts/comments/{comment_id}/replies")
async def get_post_comment_replies(
    comment_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """get post comment replies."""
    return post_comment_reply_service.get_post_comment_reply(db, comment_id=comment_id)


@router.post("/posts/comments/{comment_id}/replies")
async def create_post_comment_reply(
    comment_id: UUID,
    comment_reply: PostCommentReplyCreate = Body(),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """create post comment reply."""
    return post_comment_reply_service.create_post_comment_reply(
        db,
        comment_id=comment_id,
        reply=comment_reply.reply,
        author_id=current_user.get("sub"),
    )


@router.patch("/posts/comments/replies/{reply_id}")
async def update_post_comment_reply(
    reply_id: UUID,
    comment_reply: PostCommentReplyCreate = Body(),
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """update post comment reply."""
    return post_comment_reply_service.update_post_comment_reply(
        db,
        reply_id=reply_id,
        reply=comment_reply.reply,
        author_id=current_user.get("sub"),
    )


@router.delete("/posts/comments/replies/{reply_id}")
async def delete_post_comment_reply(
    reply_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    """delete post comment reply."""
    return post_comment_reply_service.delete_post_comment_reply(
        db, reply_id=reply_id, author_id=current_user.get("sub")
    )
