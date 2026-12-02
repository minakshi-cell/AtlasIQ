from sqlalchemy import select
from sqlalchemy.orm import Session

from src.auth.models import User
from src.auth.service import register_user, authenticate_user
from src.auth.email_verification import create_verification_token, verify_email
from src.auth.password_reset import create_password_reset_token, reset_password
from src.auth.email_service import (
    send_verification_email,
    send_password_reset_email,
)


def process_auth_action(db: Session, action: dict):
    action_type = action.get("action")

    if action_type == "login":
        identifier = action.get("identifier", "").strip()
        password = action.get("password", "")

        if not identifier or not password:
            return {"success": False, "message": "Please enter your login details."}

        user = authenticate_user(db, identifier, password)

        if user is None:
            return {
                "success": False,
                "message": "Login failed. Check your details, account verification, or try again later."
            }

        return {"success": True, "user": user}

    if action_type == "signup":
        username = action.get("username", "").strip()
        email = action.get("email", "").strip()
        password = action.get("password", "")
        confirm = action.get("confirm", "")

        if not all([username, email, password, confirm]):
            return {"success": False, "message": "Please complete all fields."}

        if password != confirm:
            return {"success": False, "message": "Passwords do not match."}

        try:
            user = register_user(db, username, email, password)
            token = create_verification_token(db, user)
            send_verification_email(user.email, token)

            return {
                "success": True,
                "message": "Account created. Please check your email to verify your account."
            }

        except ValueError as error:
            return {"success": False, "message": str(error)}
        except Exception:
            db.rollback()
            return {
                "success": False,
                "message": "Account created or pending verification. Email delivery failed. Please contact the administrator."
            }

    if action_type == "forgot":
        email = action.get("email", "").strip().lower()

        if email:
            user = db.scalar(select(User).where(User.email == email))

            if user and user.is_active and user.email_verified:
                try:
                    token = create_password_reset_token(db, user)
                    send_password_reset_email(user.email, token)
                except Exception:
                    db.rollback()

        return {
            "success": True,
            "message": "If an active account exists with that email, a password reset link will be sent."
        }

    return {"success": False, "message": "Invalid authentication request."}


def process_email_verification(db: Session, token: str) -> bool:
    if not token:
        return False
    return verify_email(db, token)


def process_password_reset(db: Session, token: str, new_password: str, confirm_password: str):
    if not token:
        return {"success": False, "message": "Invalid or expired reset link."}

    if new_password != confirm_password:
        return {"success": False, "message": "Passwords do not match."}

    try:
        success = reset_password(db, token, new_password)
    except ValueError as error:
        return {"success": False, "message": str(error)}

    if not success:
        return {"success": False, "message": "Invalid, expired, or already used reset link."}

    return {"success": True, "message": "Password reset successful. You can now sign in."}
