import streamlit as st

from src.auth.database import SessionLocal
from src.auth.init_db import initialize_database
from src.auth.controller import (
    process_auth_action,
    process_email_verification,
    process_password_reset,
)
from dashboard.auth_ui import render_auth_page


def render_dashboard_gate():
    initialize_database()

    # Handle email verification links
    if st.query_params.get("verify_email") == "1":
        token = st.query_params.get("token", "")

        with SessionLocal() as db:
            verified = process_email_verification(db, token)

        st.query_params.clear()

        if verified:
            st.success("Email verified successfully! You can now sign in.")
        else:
            st.error("Verification link is invalid, expired, or already used.")

        st.session_state.auth_view = "login"

    # Handle password reset links
    if st.query_params.get("reset_password") == "1":
        token = st.query_params.get("token", "")

        st.title("Reset Your AtlasIQ Password")
        st.caption("Choose a new password for your account.")

        with st.form("password_reset_form"):
            new_password = st.text_input(
                "New Password (12–128 characters)",
                type="password",
            )
            confirm_password = st.text_input(
                "Confirm New Password",
                type="password",
            )
            submitted = st.form_submit_button("Reset Password")

        if submitted:
            with SessionLocal() as db:
                result = process_password_reset(
                    db,
                    token,
                    new_password,
                    confirm_password,
                )

            if result["success"]:
                st.success(result["message"])
                st.query_params.clear()
                st.session_state.auth_view = "login"
            else:
                st.error(result["message"])

        if st.button("Back to Sign In"):
            st.query_params.clear()
            st.session_state.auth_view = "login"
            st.rerun()

        return False

    # Check existing authenticated session
    if st.session_state.get("authenticated", False):
        st.sidebar.success(
            f"Signed in as {st.session_state.get('auth_username', 'User')}"
        )

        if st.sidebar.button("Logout", use_container_width=True):
            for key in (
                "authenticated",
                "auth_user_id",
                "auth_username",
                "auth_email",
            ):
                st.session_state.pop(key, None)

            st.session_state.auth_view = "login"
            st.rerun()

        return True

    # Render login / signup / forgot password page
    action = render_auth_page()

    if action:
        with SessionLocal() as db:
            result = process_auth_action(db, action)

        if result["success"] and action.get("action") == "login":
            user = result["user"]

            st.session_state.authenticated = True
            st.session_state.auth_user_id = user.id
            st.session_state.auth_username = user.username
            st.session_state.auth_email = user.email

            st.rerun()

        elif result["success"]:
            st.success(result["message"])

        else:
            st.error(result["message"])

    return False
