import os
from urllib.parse import urlencode

from dotenv import load_dotenv

from src.auth.google_oauth_email import send_gmail_email


load_dotenv()


def send_secure_email(recipient, subject, body):
    return send_gmail_email(recipient, subject, body)


def send_verification_email(email, token):
    base_url = os.getenv("APP_BASE_URL")

    if not base_url:
        raise RuntimeError("Application URL is not configured.")

    query = urlencode({"token": token})
    link = f"{base_url.rstrip('/')}/?verify_email=1&{query}"

    body = (
        "Welcome to AtlasIQ!\n\n"
        "Please verify your email address using the link below:\n\n"
        f"{link}\n\n"
        "This link expires in 15 minutes.\n"
        "If you did not create this account, please ignore this email."
    )

    send_secure_email(
        email,
        "Verify your AtlasIQ account",
        body,
    )


def send_password_reset_email(email, token):
    base_url = os.getenv("APP_BASE_URL")

    if not base_url:
        raise RuntimeError("Application URL is not configured.")

    query = urlencode({"token": token})
    link = f"{base_url.rstrip('/')}/?reset_password=1&{query}"

    body = (
        "A password reset was requested for your AtlasIQ account.\n\n"
        "Use the link below to reset your password:\n\n"
        f"{link}\n\n"
        "This link expires in 15 minutes.\n"
        "If you did not request this reset, please ignore this email."
    )

    send_secure_email(
        email,
        "Reset your AtlasIQ password",
        body,
    )
