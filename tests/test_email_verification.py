import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.auth.database import Base
from src.auth.models import User
from src.auth.security import hash_password
from src.auth.email_verification import (
    create_verification_token,
    verify_email,
)


@pytest.fixture
def db_session():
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


def create_unverified_user(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=hash_password("AtlasIQ-Secure-2026"),
        is_active=False,
        email_verified=False,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def test_verification_token_activates_user(db_session):
    user = create_unverified_user(db_session)

    token = create_verification_token(db_session, user)

    assert verify_email(db_session, token) is True

    db_session.refresh(user)

    assert user.email_verified is True
    assert user.is_active is True


def test_verification_token_can_only_be_used_once(db_session):
    user = create_unverified_user(db_session)

    token = create_verification_token(db_session, user)

    assert verify_email(db_session, token) is True
    assert verify_email(db_session, token) is False


def test_invalid_verification_token_is_rejected(db_session):
    assert verify_email(db_session, "invalid-token") is False


def test_expired_verification_token_is_rejected(db_session):
    from datetime import timedelta
    from src.auth.models import EmailVerificationToken, utc_now
    from src.auth.security import hash_reset_token

    user = create_unverified_user(db_session)

    record = EmailVerificationToken(
        user_id=user.id,
        token_hash=hash_reset_token("expired-token"),
        expires_at=utc_now() - timedelta(minutes=1),
    )

    db_session.add(record)
    db_session.commit()

    assert verify_email(db_session, "expired-token") is False

    db_session.refresh(user)

    assert user.email_verified is False
    assert user.is_active is False
