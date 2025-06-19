### FILE: medintel/modules/auth.py
"""
Fully‑featured authentication helper for MedIntel.

• Login / logout via streamlit‑authenticator (≥ 0.3.x)
• Secure sign‑up with bcrypt‑hashed passwords
• Role field per user (user / admin / etc.)
• Optional e‑mail pre‑authorisation list
• Placeholder for e‑mail verification (add SMTP later)
"""

from pathlib import Path
import yaml
import streamlit as st
import streamlit_authenticator as stauth
from streamlit_authenticator.utilities.hasher import Hasher

CONFIG_PATH = Path(".streamlit/config.yaml")

# ─────────────────────────────────────────────────────────────────────────────
# Bootstrap default config (admin / admin) on first run
# ─────────────────────────────────────────────────────────────────────────────
def init_auth_file() -> None:
    if CONFIG_PATH.exists():
        return

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    default_cfg = {
        "credentials": {
            "usernames": {
                "admin": {
                    "email": "admin@example.com",
                    "name": "Admin",
                    "password": Hasher().hash("admin"),
                    "role": "admin",
                }
            }
        },
        "cookie": {
            "expiry_days": 7,
            "key": "medintel_key",
            "name": "medintel_cookie",
        },
        "preauthorized": {
            # Leave list empty → open sign‑up for any e‑mail
            "emails": ["admin@example.com"],
        },
    }
    CONFIG_PATH.write_text(yaml.safe_dump(default_cfg))

# ─────────────────────────────────────────────────────────────────────────────
# Internal helpers
# ─────────────────────────────────────────────────────────────────────────────
def _load_cfg():
    return yaml.safe_load(CONFIG_PATH.read_text())

def _save_cfg(cfg):
    CONFIG_PATH.write_text(yaml.safe_dump(cfg))

def _send_verification_email(email: str):
    # placeholder – add real SMTP later
    print(f"[DEBUG] Would send verification e‑mail to {email}")

# ─────────────────────────────────────────────────────────────────────────────
# Public API
# ─────────────────────────────────────────────────────────────────────────────
def login():
    """
    Render login form.
    Returns (authenticator, name, username, status)
    """
    cfg = _load_cfg()
    authenticator = stauth.Authenticate(
        cfg["credentials"],
        cfg["cookie"]["name"],
        cfg["cookie"]["key"],
        cfg["cookie"]["expiry_days"],
    )

    # location MUST be first arg on v0.3.x
    name, status, username = authenticator.login(
        location="main",
        fields={
            "Form name": "Login",
            "Username": "Username",
            "Password": "Password",
        },
    )

    if status is False:
        st.error("⚠ Incorrect username or password")
    elif status is None:
        st.warning("Please enter your credentials")

    return authenticator, name, username, status


def logout(authenticator):
    authenticator.logout("Logout", "sidebar")


def get_user_role(username: str) -> str:
    cfg = _load_cfg()
    return cfg["credentials"]["usernames"].get(username, {}).get("role", "user")


def signup():
    """
    Render sign‑up form and append new user to YAML.
    """
    cfg = _load_cfg()
    st.subheader("Sign Up")

    username = st.text_input("Username")
    fullname = st.text_input("Full name")
    email    = st.text_input("Email")
    role     = st.selectbox("Role", ["user", "admin"], index=0)
    pw1      = st.text_input("Password", type="password")
    pw2      = st.text_input("Confirm password", type="password")

    if "account_created" not in st.session_state:
        st.session_state.account_created = False

    allowed_emails = cfg.get("preauthorized", {}).get("emails", [])
    email_allowed  = (not allowed_emails) or (email in allowed_emails)

    if st.button("Create account") and not st.session_state.account_created:
        if pw1 != pw2:
            st.error("Passwords do not match")
            return
        if username in cfg["credentials"]["usernames"]:
            st.error("Username already exists")
            return
        if not email_allowed:
            st.error("E‑mail not pre‑authorized")
            return

        _send_verification_email(email)  # placeholder

        cfg["credentials"]["usernames"][username] = {
            "email": email,
            "name": fullname,
            "password": Hasher([pw1]).generate()[0],
            "role": role,
        }
        _save_cfg(cfg)
        st.session_state.account_created = True
        st.success("✅ Account created – please switch to Login")
