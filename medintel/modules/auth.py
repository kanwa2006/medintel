"""
Authentication helper for MedIntel (Streamlit‑Authenticator ≥ 0.3.2)
"""

from pathlib import Path
import yaml
import streamlit as st
import streamlit_authenticator as stauth
from streamlit_authenticator.utilities.hasher import Hasher

# Check if executing from root or inside the medintel subfolder, dynamically sharing the central configuration
if Path(".streamlit").exists():
    CONFIG_PATH = Path(".streamlit/config.yaml")
elif Path("../.streamlit").exists():
    CONFIG_PATH = Path("../.streamlit/config.yaml")
else:
    CONFIG_PATH = Path(".streamlit/config.yaml")


# --------------------------------------------------------------------- #
# Initialise a default config (only 'admin' user) on first run
# --------------------------------------------------------------------- #
def init_auth_file() -> None:
    if CONFIG_PATH.exists():
        return

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    default_cfg = {
        "credentials": {
            "usernames": {
                "admin": {
                    "email": "admin@example.com",
                    "name":  "Admin",
                    "password": Hasher(["admin"]).generate()[0],
                    "role": "admin",
                }
            }
        },
        "cookie": {
            "expiry_days": 7,
            "key":   "medintel_key",
            "name":  "medintel_cookie",
        },
        "preauthorized": {"emails": []},   # empty ⇒ anyone may sign‑up
    }
    CONFIG_PATH.write_text(yaml.safe_dump(default_cfg))


# --------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------- #
def _load_cfg():
    return yaml.safe_load(CONFIG_PATH.read_text())


def _save_cfg(cfg):
    CONFIG_PATH.write_text(yaml.safe_dump(cfg))


# --------------------------------------------------------------------- #
# Public API
# --------------------------------------------------------------------- #
def login():
    """
    Renders the login form and returns:
    (authenticator, display_name, username, auth_status)
    """
    cfg = _load_cfg()

    # NOTE: streamlit‑authenticator expects positional arguments here
    authenticator = stauth.Authenticate(
        cfg["credentials"],
        cfg["cookie"]["name"],
        cfg["cookie"]["key"],
        cfg["cookie"]["expiry_days"],
    )

    # Returns (name, status, username)
    name, status, username = authenticator.login(
        location="main",
        fields={
            "Form name": "Login",
            "Username":  "Username",
            "Password":  "Password",
        },
    )

    if status is False:
        st.error("❌ Incorrect username or password")
    elif status is None:
        st.info("👋 Please enter your credentials")

    return authenticator, name, username, status


def logout(authenticator):
    authenticator.logout("Logout", "sidebar")


def get_user_role(username: str) -> str:
    cfg = _load_cfg()
    return cfg["credentials"]["usernames"].get(username, {}).get("role", "user")


def signup():
    """Render the sign‑up form (open to anyone by default)."""
    cfg = _load_cfg()
    st.subheader("Sign Up")

    username = st.text_input("Username")
    fullname = st.text_input("Full name")
    email    = st.text_input("Email")
    pw1      = st.text_input("Password", type="password")
    pw2      = st.text_input("Confirm password", type="password")

    if "account_created" not in st.session_state:
        st.session_state.account_created = False

    if st.button("Create account") and not st.session_state.account_created:
        if pw1 != pw2:
            st.error("❌ Passwords do not match")
            return
        if username in cfg["credentials"]["usernames"]:
            st.error("❌ Username already exists")
            return

        # Save the new user with default 'user' role for security
        cfg["credentials"]["usernames"][username] = {
            "email":    email,
            "name":     fullname,
            "password": Hasher([pw1]).generate()[0],
            "role":     "user",
        }
        _save_cfg(cfg)
        st.session_state.account_created = True
        st.success("✅ Account created – please switch to *Login*")
        st.experimental_rerun()
