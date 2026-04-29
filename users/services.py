"""User services - business logic layer."""

from operator import add
from uuid import UUID

from sqlalchemy.orm import Session

from core.exceptions import ConflictError, NotFoundError, UserNotFoundError
from core.security import hash_password, verify_password
from users.models import User, UserProfile
from users.schemas import UserCreateUpdate, UserProfileCreate


class UserService:
    """Service for user-related operations."""

    def __init__(self):
        self.model = User

    def get_by_id(self, db: Session, user_id: str) -> User:
        """Get user by ID."""
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise NotFoundError(detail="User not found")
        return user

    def get_by_username(self, db: Session, username: str) -> User | None:
        """Get user by username."""
        return db.query(User).filter(User.username == username).first()

    def get_by_email(self, db: Session, email: str) -> User | None:
        """Get user by email."""
        return db.query(User).filter(User.email == email).first()

    def create(self, db: Session, user_in: UserCreateUpdate) -> User:
        """Create a new user."""
        # Check if username exists
        if self.get_by_username(db, user_in.username):
            raise ConflictError(detail="Username already exists")

        # Check if email exists
        if self.get_by_email(db, user_in.email):
            raise ConflictError(detail="Email already exists")

        # Create user
        user = User(
            username=user_in.username,
            email=user_in.email,
            hashed_password=hash_password(user_in.password),
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def authenticate(
        self, db: Session, username: str, password: str
    ) -> User | UserNotFoundError:
        """Authenticate user."""
        user = self.get_by_username(db, username)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def update(self, db: Session, user: User, user_in: UserCreateUpdate) -> User:
        """Update user."""
        updated_data = user_in.model_dump(exclude_unset=True)

        if "password" in updated_data:
            updated_data["hashed_password"] = hash_password(
                updated_data.pop("password")
            )

        for field, value in updated_data.items():
            setattr(user, field, value)

        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    def delete(self, db: Session, user_id: str) -> None:
        """Delete user."""
        user = self.get_by_id(db, user_id)
        db.delete(user)
        db.commit()
        db.refresh()


class UserProfileServices:
    """user profile services."""

    def __init__(self):
        self.model = UserProfile

    def get_user_profile(self, user_id: UUID, db: Session) -> UserProfile:
        """get a user's profile."""
        return db.query(self.model).filter(self.model.user_id == user_id).first()

    def create_user_profile(self, db: Session, user_id):
        """create user profile."""
        user_profile = UserProfile(user_id=user_id)
        db.add(user_profile)
        db.commit()
        db.refresh(user_profile)
        return user_profile
