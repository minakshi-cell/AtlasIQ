from datetime import datetime, timedelta, timezone

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.auth.models import User
from src.auth.security import (
    hash_password,
    password_hasher,
    verify_password,
)


MAX_LOGIN_ATTEMPTS = 5
LOCKOUT_MINUTES = 15

DUMMY_PASSWORD_HASH = password_hasher.hash(
    "AtlasIQ-Dummy-Verification-Password"
)


def utc_now_naive():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def register_user(
    db: Session,
    username: str,
    email: str,
    password: str,
):
    username = username.strip()
    email = email.strip().lower()

    if not username or len(username) > 50:
        raise ValueError("Username must contain 1 to 50 characters.")

    if not email or len(email) > 254 or "@" not in email:
        raise ValueError("Please enter a valid email address.")

    existing = db.scalar(
        select(User).where(
            (User.username == username) | (User.email == email)
        )
    )

    if existing:
        raise ValueError("Username or email is already registered.")

    user = User(
        username=username,
        email=email,
        password_hash=hash_password(password),
        is_active=False,
        email_verified=False,
    )

    db.add(user)

    try:
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError:
        db.rollback()
        raise ValueError("Username or email is already registered.")


def authenticate_user(
    db: Session,
    username_or_email: str,
    password: str,
):
    identifier = username_or_email.strip()

    user = db.scalar(
        select(User).where(
            (User.username == identifier)
            | (User.email == identifier.lower())
        )
    )

    if user is None:
        verify_password(password, DUMMY_PASSWORD_HASH)
        return None

    if not user.is_active or not user.email_verified:
        verify_password(password, user.password_hash)
        return None

    now = utc_now_naive()

    if user.locked_until:
        locked_until = user.locked_until.replace(tzinfo=None)

        if locked_until > now:
            verify_password(password, user.password_hash)
            return None

        user.locked_until = None
        user.failed_login_attempts = 0

    if not verify_password(password, user.password_hash):
        user.failed_login_attempts += 1

        if user.failed_login_attempts >= MAX_LOGIN_ATTEMPTS:
            user.locked_until = now + timedelta(
                minutes=LOCKOUT_MINUTES
            )

        db.commit()
        return None

    user.failed_login_attempts = 0
    user.locked_until = None
    db.commit()

    return user
