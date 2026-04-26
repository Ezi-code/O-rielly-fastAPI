"""User routes - API endpoints."""

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from core.exceptions import AuthenticationError
from core.security import create_access_token
from settings.database import get_db
from users.dependencies import get_current_user
from users.resources import revoke_session, save_session
from users.schemas import (
    LoginRequest,
    LoginResponse,
    Token,
    UserCreate,
    UserOut,
)
from users.services import UserService

router = APIRouter(tags=["users"], prefix="/users")
user_service = UserService()


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreate, db: Session = Depends(get_db)):
    """Register a new user."""
    return user_service.create(db, user_in=user_in)


@router.post("/login", response_model=LoginResponse, status_code=status.HTTP_200_OK)
async def login(body: LoginRequest, db: Session = Depends(get_db)):
    """Login and get access token."""
    user = user_service.authenticate(db, username=body.username, password=body.password)
    if not user:
        raise AuthenticationError(detail="Incorrect username or password")

    access_token, jti, exp = create_access_token(data={"sub": str(user.id)})
    save_session(db, jti=jti, user_id=user.id, expires_at=exp)

    return LoginResponse(
        token=Token(access_token=access_token),
        user=UserOut.model_validate(user),
    )


@router.post("/token", response_model=Token, status_code=status.HTTP_200_OK)
async def login_for_access_token(request: LoginRequest, db: Session = Depends(get_db)):
    """OAuth2 compatible token login."""
    user = user_service.authenticate(
        db, username=request.username, password=request.password
    )
    if not user:
        raise AuthenticationError(detail="Incorrect username or password")

    access_token, _, _ = create_access_token(data={"sub": str(user.id)})
    return Token(access_token=access_token)


@router.get("/me", status_code=status.HTTP_200_OK)
async def get_me(payload=Depends(get_current_user)):
    """Get current user information."""
    return {"sub": payload["sub"], "jti": payload["jti"]}


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(payload=Depends(get_current_user), db: Session = Depends(get_db)):
    """Logout and revoke current session."""
    jti = payload.get("jti")
    if not jti:
        raise AuthenticationError(detail="JTI required")
    revoke_session(db, jti=jti)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
