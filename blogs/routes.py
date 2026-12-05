"""Blog routes - API endpoints."""

from uuid import UUID

from fastapi import APIRouter, Depends, Response, status, Body
from sqlalchemy.orm import Session

from blogs.schemas import (
    Post,
    PostCreate,
    PostCommentCreate,
    PostCommentReplyCreate,
    PostCommentUpdate,
    PostCommentReply,
    PostUpdate,
)
from blogs.services import PostService, PostCommentReplyService, PostCommentService
from core.database import get_db
from users.dependencies import get_current_user
from blogs.dependencies import (
    get_post_service,
    get_post_comment_service,
    get_post_comment_reply_service,
)

router = APIRouter(tags=["blogs"], prefix="/blogs")


@router.get("/posts", response_model=list[Post], status_code=status.HTTP_200_OK)
async def get_posts(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    post_service: PostService = Depends(get_post_service),
):
    """Get all posts with pagination."""
    return post_service.get_multi(skip=skip, limit=limit)


@router.post(
    "/posts",
    status_code=status.HTTP_201_CREATED,
    response_model=Post,
)
async def create_post(
    post_in: PostCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    post_service: PostService = Depends(get_post_service),
):
    """Create a new post (authentication required)."""
    return post_service.create(db, post_in=post_in, author_id=current_user.get("sub"))


@router.get("/posts/{post_id}", response_model=Post, status_code=status.HTTP_200_OK)
async def get_post(
    post_id: UUID,
    db: Session = Depends(get_db),
    post_service: PostService = Depends(get_post_service),
):
    """Get a single post by ID."""
    return post_service.get_by_id(post_id=post_id)


@router.patch(
    "/posts/{post_id}",
    response_model=Post,
    status_code=status.HTTP_200_OK,
)
async def update_post(
    post_id: UUID,
    data: PostUpdate = Body(),
    current_user=Depends(get_current_user),
    post_service: PostService = Depends(get_post_service),
):
    """Update a post (authentication required)."""
    return post_service.update(data)


@router.delete(
    "/posts/{post_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def delete_post(
    post_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    post_service: PostService = Depends(get_post_service),
):
    """Delete a post (authentication required)."""
    post_service.delete(db, post_id=post_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


# post comment routes


@router.get("/posts/{post_id}/comments")
async def get_post_comments(
    post_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    post_comment_service: PostCommentService = Depends(get_post_comment_service),
):
    """get post comments."""
    return post_comment_service.get_post_comments(db, post_id=post_id)


@router.post("/posts/{post_id}/comments")
async def create_post_comment(
    post_id: UUID,
    db: Session = Depends(get_db),
    data: PostCommentCreate = Body(),
    current_user=Depends(get_current_user),
    post_comment_service: PostCommentService = Depends(get_post_comment_service),
):
    """create post comment."""
    return post_comment_service.create_post_comment(data)


@router.patch("/posts/{post_id}/comments/{comment_id}")
async def update_post_comment(
    current_us=Depends(get_current_user),
    comment: PostCommentUpdate = Body(),
    post_comment_service: PostCommentService = Depends(get_post_comment_service),
):
    """update post comment."""
    return post_comment_service.update_post_comment(comment)


@router.delete("/posts/{post_id}/comments/{comment_id}")
async def delete_post_comment(
    post_id: UUID,
    comment_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    post_comment_service: PostCommentService = Depends(get_post_comment_service),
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
    post_comment_reply_service: PostCommentReplyService = Depends(
        get_post_comment_reply_service
    ),
):
    """get post comment replies."""
    return post_comment_reply_service.get_post_comment_reply(db, comment_id=comment_id)


@router.post("/posts/comments/{comment_id}/replies")
async def create_post_comment_reply(
    comment_reply: PostCommentReplyCreate = Body(),
    current_user=Depends(get_current_user),
    post_comment_reply_service: PostCommentReplyService = Depends(
        get_post_comment_reply_service
    ),
):
    """create post comment reply."""
    return post_comment_reply_service.create_post_comment_reply(comment_reply)


@router.patch("/posts/comments/replies/{reply_id}")
async def update_post_comment_reply(
    comment_reply: PostCommentReply = Body(),
    current_user=Depends(get_current_user),
    post_comment_reply_service: PostCommentReplyService = Depends(
        get_post_comment_reply_service
    ),
):
    """update post comment reply."""
    return post_comment_reply_service.update_post_comment_reply(comment_reply)


@router.delete("/posts/comments/replies/{reply_id}")
async def delete_post_comment_reply(
    reply_id: UUID,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
    post_comment_reply_service: PostCommentReplyService = Depends(
        get_post_comment_reply_service
    ),
):
    """delete post comment reply."""
    return post_comment_reply_service.delete_post_comment_reply(
        reply_id=reply_id, author_id=current_user.get("sub")
    )
