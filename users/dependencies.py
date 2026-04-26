"""User dependencies."""

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from core.exceptions import AuthenticationError
from core.security import decode_token
from settings.database import get_db
from users.resources import is_session_active

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/users/token")


def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> dict:
    """Get current authenticated user from token."""
    try:
        payload = decode_token(token)
    except Exception:
        raise AuthenticationError(detail="Invalid token")

    jti = payload.get("jti")
    if not jti or not is_session_active(db, jti):
        raise AuthenticationError(detail="Token is revoked or inactive")

    return payload


def get_current_user_optional(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
) -> dict | None:
    """Get current user if authenticated, None otherwise."""
    try:
        return get_current_user(token, db)
    except HTTPException:
        return None
