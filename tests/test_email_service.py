from unittest.mock import patch

import pytest

from src.auth.email_service import (
    send_secure_email,
    send_verification_email,
    send_password_reset_email,
)


@pytest.fixture
def email_environment(monkeypatch):
    monkeypatch.setenv("APP_BASE_URL", "http://localhost:8501")


def test_secure_email_uses_gmail_api(email_environment):
    with patch(
        "src.auth.email_service.send_gmail_email"
    ) as mock_send:
        mock_send.return_value = {"id": "test-message-id"}

        result = send_secure_email(
            "recipient@example.com",
            "Test Subject",
            "Test email body",
        )

        mock_send.assert_called_once_with(
            "recipient@example.com",
            "Test Subject",
            "Test email body",
        )
        assert result == {"id": "test-message-id"}


def test_email_does_not_require_smtp_configuration(monkeypatch):
    for key in (
        "SMTP_HOST",
        "SMTP_PORT",
        "SMTP_USERNAME",
        "SMTP_PASSWORD",
        "SMTP_FROM_EMAIL",
    ):
        monkeypatch.delenv(key, raising=False)

    with patch(
        "src.auth.email_service.send_gmail_email"
    ) as mock_send:
        send_secure_email(
            "recipient@example.com",
            "Subject",
            "Body",
        )

        mock_send.assert_called_once_with(
            "recipient@example.com",
            "Subject",
            "Body",
        )


def test_verification_email_contains_verification_link(email_environment):
    with patch(
        "src.auth.email_service.send_secure_email"
    ) as mock_send:
        send_verification_email("user@example.com", "test-token")

        args = mock_send.call_args.args

        assert args[0] == "user@example.com"
        assert args[1] == "Verify your AtlasIQ account"
        assert "verify_email=1" in args[2]
        assert "token=test-token" in args[2]
        assert "15 minutes" in args[2]


def test_password_reset_email_contains_reset_link(email_environment):
    with patch(
        "src.auth.email_service.send_secure_email"
    ) as mock_send:
        send_password_reset_email("user@example.com", "reset-token")

        args = mock_send.call_args.args

        assert args[0] == "user@example.com"
        assert args[1] == "Reset your AtlasIQ password"
        assert "reset_password=1" in args[2]
        assert "token=reset-token" in args[2]
        assert "15 minutes" in args[2]


def test_verification_email_requires_application_url(
    email_environment, monkeypatch
):
    monkeypatch.delenv("APP_BASE_URL")

    with pytest.raises(RuntimeError, match="Application URL"):
        send_verification_email("user@example.com", "test-token")


def test_password_reset_email_requires_application_url(
    email_environment, monkeypatch
):
    monkeypatch.delenv("APP_BASE_URL")

    with pytest.raises(RuntimeError, match="Application URL"):
        send_password_reset_email("user@example.com", "reset-token")
