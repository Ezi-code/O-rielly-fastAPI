"""User routes - API endpoints."""

from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session

from core.exceptions import AuthenticationError, NotFoundError
from core.security import create_access_token
from settings.database import get_db
from users.dependencies import get_current_user
from users.resources import revoke_session, save_session
from users.schemas import (
    LoginRequest,
    LoginResponse,
    Token,
    UserCreateUpdate,
    UserOut,
    UserProfile,
)
from users.services import UserProfileServices, UserService

router = APIRouter(tags=["users"], prefix="/users")
user_service = UserService()
user_profile_service = UserProfileServices()


@router.post("/register", response_model=UserOut, status_code=status.HTTP_201_CREATED)
async def register(user_in: UserCreateUpdate, db: Session = Depends(get_db)):
    """Register a new user."""
    user = user_service.create(db, user_in=user_in)
    user_profile_service.create_user_profile(db, user_id=user.id)
    return user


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


@router.get("/me", status_code=status.HTTP_200_OK, response_model=UserProfile)
async def get_me(payload=Depends(get_current_user), db: Session = Depends(get_db)):
    """Get current user information."""

    user = user_service.get_by_id(user_id=payload.get("sub"), db=db)
    user_profile = user_profile_service.get_user_profile(user_id=user.id, db=db)
    if not user_profile:
        raise NotFoundError(
            detail="User profile not found. Please complete your profile setup."
        )
    return user_profile


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(payload=Depends(get_current_user), db: Session = Depends(get_db)):
    """Logout and revoke current session."""
    jti = payload.get("jti")
    if not jti:
        raise AuthenticationError(detail="JTI required")
    revoke_session(db, jti=jti)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
