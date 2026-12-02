from datetime import timedelta

import pytest

from src.auth.models import PasswordResetToken, User, utc_now
from src.auth.security import hash_password, hash_reset_token, verify_password
from src.auth.password_reset import (
    create_password_reset_token,
    reset_password,
)


@pytest.fixture
def db_session():
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    from sqlalchemy.pool import StaticPool
    from src.auth.database import Base

    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(bind=engine)

    TestingSession = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False,
    )

    db = TestingSession()

    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)
        engine.dispose()


def create_verified_user(db):
    user = User(
        username="resetuser",
        email="reset@example.com",
        password_hash=hash_password("AtlasIQ-Old-Password-2026"),
        is_active=True,
        email_verified=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def test_valid_reset_token_changes_password(db_session):
    user = create_verified_user(db_session)
    token = create_password_reset_token(db_session, user)

    assert reset_password(
        db_session, token, "AtlasIQ-New-Password-2026"
    ) is True

    db_session.refresh(user)

    assert verify_password(
        "AtlasIQ-New-Password-2026", user.password_hash
    )


def test_reset_token_can_only_be_used_once(db_session):
    user = create_verified_user(db_session)
    token = create_password_reset_token(db_session, user)

    assert reset_password(
        db_session, token, "AtlasIQ-New-Password-2026"
    ) is True

    assert reset_password(
        db_session, token, "AtlasIQ-Another-Password-2026"
    ) is False


def test_invalid_reset_token_is_rejected(db_session):
    assert reset_password(
        db_session, "invalid-token", "AtlasIQ-New-Password-2026"
    ) is False


def test_expired_reset_token_is_rejected(db_session):
    user = create_verified_user(db_session)

    record = PasswordResetToken(
        user_id=user.id,
        token_hash=hash_reset_token("expired-reset-token"),
        expires_at=utc_now() - timedelta(minutes=1),
    )
    db_session.add(record)
    db_session.commit()

    assert reset_password(
        db_session, "expired-reset-token", "AtlasIQ-New-Password-2026"
    ) is False


def test_unverified_user_cannot_receive_reset_token(db_session):
    user = create_verified_user(db_session)
    user.email_verified = False
    db_session.commit()

    with pytest.raises(ValueError):
        create_password_reset_token(db_session, user)


def test_new_reset_token_invalidates_previous_token(db_session):
    user = create_verified_user(db_session)

    first_token = create_password_reset_token(db_session, user)
    second_token = create_password_reset_token(db_session, user)

    assert reset_password(
        db_session, first_token, "AtlasIQ-New-Password-2026"
    ) is False

    assert reset_password(
        db_session, second_token, "AtlasIQ-New-Password-2026"
    ) is True
