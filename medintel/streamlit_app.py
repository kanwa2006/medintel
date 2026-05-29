import streamlit as st
import pandas as pd
from pathlib import Path

from modules import (
    ocr_report_parser as ocr,
    health_query_bot   as bot,
    health_tracker     as tracker,
    tts_component      as tts,
    auth               as authmod,
)

st.set_page_config(page_title="MedIntel", page_icon="🏥")

# ───────────────────────  AUTH  ───────────────────────
authmod.init_auth_file()

panel = st.sidebar.radio("Select", ["Login", "Sign Up"])
if panel == "Sign Up":
    authmod.signup()
    st.stop()

authenticator, name, username, auth_status = authmod.login()
if auth_status is not True:
    st.stop()          # show nothing else until logged‑in

role = authmod.get_user_role(username)
if role == "admin":
    st.sidebar.success("👑 Admin access granted")
authmod.logout(authenticator)

# ───────────────────────  VOICE  ──────────────────────
st.sidebar.markdown("### 🔊 Voice")
voice_speed = st.sidebar.radio("Playback speed", ["Normal (1x)", "Slow (0.6x)"], 0)
speed = 1.0 if voice_speed.startswith("Normal") else 0.6

# ───────────────────────  NAV  ───────────────────────
pages = ["🏥 Q&A Chat", "📄 Report Analyzer", "📈 Daily Tracker"]
if role == "admin":
    pages.append("🔧 Admin Panel")
choice = st.sidebar.radio("Navigate", pages)

# ======================  Q & A CHAT  ======================
if choice == "🏥 Q&A Chat":
    st.title("Medical Q&A")
    q = st.text_input("Ask a health question")
    if st.button("Answer") and q:
        reply = bot.ask_medical_question(q)
        st.markdown(f"### 🩺 Answer\n{reply}")
        tts.speak(reply, rate=speed, lang="en-US", voice_substr="Google")

# ====================  REPORT ANALYSER  ===================
elif choice == "📄 Report Analyzer":
    st.title("Upload a Lab Report")
    up = st.file_uploader("PDF or image", type=["pdf", "png", "jpg", "jpeg"])
    if up:
        text = ocr.extract_text(up)
        vals = ocr.parse_lab_values(text)
        st.subheader("Key values")
        st.json(vals)
        st.subheader("Explanation")
        explanation = bot.ask_medical_question(
            f"Explain these lab values for a layperson:\n{text[:4000]}"
        )
        st.write(explanation)
        if st.button("🔈 Speak explanation"):
            tts.speak(explanation, rate=speed, lang="en-US", voice_substr="Google")

# ===================  DAILY HEALTH TRACKER  ===============
elif choice == "📈 Daily Tracker":
    st.title("Daily Health Tracker")
    tracker.init_db()

    c1, c2, c3 = st.columns(3)
    weight = c1.number_input("Weight (kg)", 0.0, 200.0, step=0.1)
    steps  = c2.number_input("Steps walked", 0, 50000, step=100)
    sleep  = c3.slider("Sleep (h)", 0.0, 12.0, 7.0)

    if st.button("Save entry"):
        tracker.save_entry(username, weight, steps, sleep)
        st.success("Saved!")
        tts.speak("Health data saved", rate=speed, lang="en-US", voice_substr="Google")

    st.subheader("📅 Progress")
    df = tracker.load_dataframe(username)
    if not df.empty:
        st.dataframe(df)
        st.line_chart(df.set_index("entry_date")[["weight", "steps", "sleep"]])
    else:
        st.info("No data yet. Enter today’s stats!")

# ========================  ADMIN  =========================
elif choice == "🔧 Admin Panel" and role == "admin":
    st.title("Admin Panel")
    st.success(f"Welcome, {name} 👑")
    st.write("Here you could manage users, inspect logs, etc.")

# ========================  FOOTER  ========================
st.sidebar.markdown("---")
st.sidebar.warning(
    "⚠️ **Medical Disclaimer**\n\n"
    "MedIntel is an AI educational prototype. "
    "All analysis and summaries are for informational purposes only and **do not** constitute clinical advice. "
    "Consult a licensed physician for any healthcare concerns."
)
st.sidebar.markdown("---")
image_path = Path(__file__).parent / "assets" / "architecture_diagram.png"
if image_path.exists():
    st.sidebar.image(str(image_path), use_container_width=True)
