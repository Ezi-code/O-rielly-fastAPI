"""User resources - session management."""

from datetime import datetime, timezone

from sqlalchemy.orm import Session

from users.models import UserSession


def save_session(db: Session, *, jti: str, user_id: str, expires_at: datetime) -> None:
    """Save a user session."""
    session = UserSession(jti=jti, user_id=user_id, expires_at=expires_at)
    db.add(session)
    db.commit()


def revoke_session(db: Session, jti: str) -> None:
    """Revoke a user session."""
    session = db.query(UserSession).filter(UserSession.jti == jti).first()
    if session and not session.revoked:
        session.revoked = True
        db.add(session)
        db.commit()


def is_session_active(db: Session, jti: str) -> bool:
    """Check if a session is active."""
    session = db.query(UserSession).filter(UserSession.jti == jti).first()
    if not session:
        return False
    if session.expires_at.replace(tzinfo=timezone.utc) < datetime.now(timezone.utc):
        return False
    return not session.revoked
