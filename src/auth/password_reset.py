from datetime import datetime, timedelta, timezone

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from src.auth.models import PasswordResetToken, User
from src.auth.security import (
    generate_reset_token,
    hash_password,
    hash_reset_token,
    validate_password,
)


RESET_TOKEN_MINUTES = 15


def utc_now_naive():
    return datetime.now(timezone.utc).replace(tzinfo=None)


def create_password_reset_token(db: Session, user: User) -> str:
    if not user.is_active or not user.email_verified:
        raise ValueError("Password reset requires an active, verified account.")

    now = utc_now_naive()

    db.execute(
        update(PasswordResetToken)
        .where(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.used_at.is_(None),
        )
        .values(used_at=now)
    )

    raw_token = generate_reset_token()

    reset_record = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_reset_token(raw_token),
        expires_at=now + timedelta(minutes=RESET_TOKEN_MINUTES),
    )

    db.add(reset_record)
    db.commit()

    return raw_token


def reset_password(
    db: Session,
    raw_token: str,
    new_password: str,
) -> bool:
    validate_password(new_password)

    now = utc_now_naive()
    token_hash = hash_reset_token(raw_token)

    record = db.scalar(
        select(PasswordResetToken).where(
            PasswordResetToken.token_hash == token_hash
        )
    )

    if record is None:
        return False

    user = db.get(User, record.user_id)

    if user is None or not user.is_active or not user.email_verified:
        return False

    # Atomically consume the token. Only one request can succeed.
    result = db.execute(
        update(PasswordResetToken)
        .where(
            PasswordResetToken.id == record.id,
            PasswordResetToken.used_at.is_(None),
            PasswordResetToken.expires_at > now,
        )
        .values(used_at=now)
    )

    if result.rowcount != 1:
        db.rollback()
        return False

    user.password_hash = hash_password(new_password)
    user.failed_login_attempts = 0
    user.locked_until = None

    # Invalidate all other unused reset links.
    db.execute(
        update(PasswordResetToken)
        .where(
            PasswordResetToken.user_id == user.id,
            PasswordResetToken.id != record.id,
            PasswordResetToken.used_at.is_(None),
        )
        .values(used_at=now)
    )

    db.commit()
    return True
