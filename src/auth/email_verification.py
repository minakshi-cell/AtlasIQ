from datetime import timedelta

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from src.auth.models import EmailVerificationToken, User, utc_now
from src.auth.security import generate_reset_token, hash_reset_token


VERIFICATION_TOKEN_MINUTES = 15


def create_verification_token(db: Session, user: User) -> str:
    now = utc_now()

    db.execute(
        update(EmailVerificationToken)
        .where(
            EmailVerificationToken.user_id == user.id,
            EmailVerificationToken.used_at.is_(None),
        )
        .values(used_at=now)
    )

    raw_token = generate_reset_token()

    record = EmailVerificationToken(
        user_id=user.id,
        token_hash=hash_reset_token(raw_token),
        expires_at=now + timedelta(minutes=VERIFICATION_TOKEN_MINUTES),
    )

    db.add(record)
    db.commit()

    return raw_token


def verify_email(db: Session, raw_token: str) -> bool:
    now = utc_now()
    token_hash = hash_reset_token(raw_token)

    record = db.scalar(
        select(EmailVerificationToken).where(
            EmailVerificationToken.token_hash == token_hash
        )
    )

    if record is None or record.used_at is not None:
        return False

    if record.expires_at <= now:
        return False

    user = db.get(User, record.user_id)

    if user is None:
        return False

    user.email_verified = True
    user.is_active = True
    record.used_at = now

    db.commit()

    return True
