import streamlit as st
import pandas as pd
from modules import (
    ocr_report_parser as ocr,
    health_query_bot as bot,
    health_tracker as tracker,
    tts_component as tts,
    auth as authmod,
)

st.set_page_config(page_title="MedIntel", page_icon="🏥")

# ── Auth bootstrap ──────────────────────────────────────────────────────────
authmod.init_auth_file()

auth_choice = st.sidebar.radio("Select", ["Login", "Sign Up"])
if auth_choice == "Sign Up":
    authmod.signup()
    st.stop()
else:
    authenticator, name, username, auth_status = authmod.login()
    role = authmod.get_user_role(username)
    if role == "admin":
        st.sidebar.success("👑 Admin access granted")
    authmod.logout(authenticator)
    if auth_status is not True:
        st.stop()

# ── Sidebar voice options ───────────────────────────────────────────────────
st.sidebar.markdown("### 🔊 Voice")
voice_speed = st.sidebar.radio("Playback speed", ["Normal (1x)", "Slow (0.6x)"], index=0)
speed_value = 1.0 if voice_speed.startswith("Normal") else 0.6

# ── Page navigation ─────────────────────────────────────────────────────────
pages = ["🏥 Q&A Chat", "📄 Report Analyzer", "📈 Daily Tracker"]
if role == "admin":
    pages.append("🔧 Admin Panel")
choice = st.sidebar.radio("Navigate", pages)

# ── Q&A Chat ────────────────────────────────────────────────────────────────
# ── Q&A Chat ────────────────────────────────────────────────────────────────
if choice == "🏥 Q&A Chat":
    st.title("Medical Q&A")
    q = st.text_input("Ask a health question")
    if st.button("Answer") and q:
        reply = bot.ask_medical_question(q)
        st.markdown(f"### 🩺 Answer:\n{reply}")
        tts.speak(reply, rate=speed_value, lang="en-US", voice_substr="Google")




# ── Report Analyzer ────────────────────────────────────────────────────────
elif choice == "📄 Report Analyzer":
    st.title("Upload a Lab Report")
    up = st.file_uploader("PDF or image", type=["pdf", "png", "jpg", "jpeg"])
    if up:
        text = ocr.extract_text(up)
        vals = ocr.parse_lab_values(text)
        st.subheader("Key values:")
        st.json(vals)
        st.subheader("Explanation:")
        explanation = bot.ask_medical_question(
            f"Explain these lab values for a layperson:\n{text[:4000]}"
        )
        st.write(explanation)
        if st.button("🔈 Speak explanation"):
            tts.speak(explanation, rate=speed_value, lang="en-US", voice_substr="Google")



# ── Daily Health Tracker ────────────────────────────────────────────────────
elif choice == "📈 Daily Tracker":
    st.title("Daily Health Tracker")
    tracker.init_db()

    col1, col2, col3 = st.columns(3)
    weight = col1.number_input("Weight (kg)", 0.0, 200.0, step=0.1)
    steps = col2.number_input("Steps Walked", 0, 50000, step=100)
    sleep = col3.slider("Sleep (h)", 0.0, 12.0, 7.0)

    if st.button("Save Entry"):
        tracker.save_entry(weight, steps, sleep)
        st.success("Saved!")
        tts.speak("Health data saved", rate=speed_value, lang="en-US", voice_substr="Google")

    st.subheader("📅 Progress")
    df = tracker.load_dataframe()
    if not df.empty:
        st.dataframe(df)
        st.line_chart(df.set_index("entry_date")[["weight", "steps", "sleep"]])
    else:
        st.info("No data yet. Enter today’s stats!")

# ── Admin Panel ────────────────────────────────────────────────────────────
elif choice == "🔧 Admin Panel" and role == "admin":
    st.title("Admin Panel")
    st.success("Welcome, Admin! 👑")
    st.write("Here you could manage system users, reset passwords, or check logs.")

# ── Footer ─────────────────────────────────────────────────────────────────
st.sidebar.markdown("---")
st.sidebar.image("assets/architecture_diagram.png", use_container_width=True)
