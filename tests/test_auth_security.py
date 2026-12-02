import pytest

from src.auth.security import (
    generate_reset_token,
    hash_password,
    hash_reset_token,
    validate_password,
    verify_password,
)


def test_password_is_stored_as_hash():
    password = "AtlasIQ-Secure-2026"
    password_hash = hash_password(password)

    assert password_hash != password
    assert password_hash.startswith("$argon2")


def test_correct_password_is_verified():
    password = "AtlasIQ-Secure-2026"
    password_hash = hash_password(password)

    assert verify_password(password, password_hash) is True


def test_incorrect_password_is_rejected():
    password_hash = hash_password("AtlasIQ-Secure-2026")

    assert verify_password("Wrong-Password-2026", password_hash) is False


def test_password_below_minimum_length_is_rejected():
    with pytest.raises(ValueError):
        validate_password("Short123")


def test_password_above_maximum_length_is_rejected():
    with pytest.raises(ValueError):
        validate_password("A" * 129)


def test_password_with_valid_length_is_accepted():
    validate_password("AtlasIQ-Secure-2026")


def test_reset_tokens_are_random():
    first_token = generate_reset_token()
    second_token = generate_reset_token()

    assert first_token != second_token


def test_reset_token_is_stored_as_hash():
    token = generate_reset_token()
    token_hash = hash_reset_token(token)

    assert token_hash != token
    assert len(token_hash) == 64
