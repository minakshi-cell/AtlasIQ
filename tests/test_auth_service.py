import pytest

from src.auth.models import User
from src.auth.security import verify_password
from src.auth.service import (
    authenticate_user,
    register_user,
    MAX_LOGIN_ATTEMPTS,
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
    user = register_user(
        db,
        "loginuser",
        "login@example.com",
        "AtlasIQ-Secure-2026",
    )
    user.email_verified = True
    user.is_active = True
    db.commit()
    db.refresh(user)
    return user


def test_registration_stores_hashed_password(db_session):
    user = register_user(
        db_session,
        "newuser",
        "new@example.com",
        "AtlasIQ-Secure-2026",
    )

    assert user.password_hash != "AtlasIQ-Secure-2026"
    assert verify_password("AtlasIQ-Secure-2026", user.password_hash)
    assert user.is_active is False
    assert user.email_verified is False


def test_duplicate_username_is_rejected(db_session):
    register_user(
        db_session,
        "duplicate",
        "first@example.com",
        "AtlasIQ-Secure-2026",
    )

    with pytest.raises(ValueError):
        register_user(
            db_session,
            "duplicate",
            "second@example.com",
            "AtlasIQ-Secure-2026",
        )


def test_duplicate_email_is_rejected(db_session):
    register_user(
        db_session,
        "firstuser",
        "duplicate@example.com",
        "AtlasIQ-Secure-2026",
    )

    with pytest.raises(ValueError):
        register_user(
            db_session,
            "seconduser",
            "duplicate@example.com",
            "AtlasIQ-Secure-2026",
        )


def test_unverified_user_cannot_login(db_session):
    user = register_user(
        db_session,
        "unverified",
        "unverified@example.com",
        "AtlasIQ-Secure-2026",
    )

    assert authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Secure-2026",
    ) is None


def test_verified_user_can_login_with_username(db_session):
    user = create_verified_user(db_session)

    result = authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Secure-2026",
    )

    assert result is not None
    assert result.id == user.id


def test_verified_user_can_login_with_email(db_session):
    user = create_verified_user(db_session)

    result = authenticate_user(
        db_session,
        user.email,
        "AtlasIQ-Secure-2026",
    )

    assert result is not None
    assert result.id == user.id


def test_wrong_password_increments_failed_attempts(db_session):
    user = create_verified_user(db_session)

    result = authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Wrong-Password-2026",
    )

    db_session.refresh(user)

    assert result is None
    assert user.failed_login_attempts == 1


def test_account_locks_after_five_failed_attempts(db_session):
    user = create_verified_user(db_session)

    for _ in range(MAX_LOGIN_ATTEMPTS):
        assert authenticate_user(
            db_session,
            user.username,
            "AtlasIQ-Wrong-Password-2026",
        ) is None

    db_session.refresh(user)

    assert user.failed_login_attempts == MAX_LOGIN_ATTEMPTS
    assert user.locked_until is not None


def test_locked_account_rejects_correct_password(db_session):
    user = create_verified_user(db_session)

    for _ in range(MAX_LOGIN_ATTEMPTS):
        authenticate_user(
            db_session,
            user.username,
            "AtlasIQ-Wrong-Password-2026",
        )

    assert authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Secure-2026",
    ) is None


def test_successful_login_resets_failed_attempts(db_session):
    user = create_verified_user(db_session)

    authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Wrong-Password-2026",
    )

    result = authenticate_user(
        db_session,
        user.username,
        "AtlasIQ-Secure-2026",
    )

    db_session.refresh(user)

    assert result is not None
    assert user.failed_login_attempts == 0
    assert user.locked_until is None
