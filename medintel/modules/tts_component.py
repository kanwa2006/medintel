import streamlit.components.v1 as components
import json, uuid

def speak(text: str, rate: float = 1.0, lang: str = "en-US", voice_substr: str | None = None):
    btn_id = "btn_" + uuid.uuid4().hex[:8]
    escaped = json.dumps(text)
    escaped_lang = json.dumps(lang)
    escaped_voice = json.dumps(voice_substr)

    components.html(f"""
    <script src="https://unpkg.com/easy-speech/dist/easy-speech.min.js"></script>
    <button id="{btn_id}">🔈 Speak</button>
    <script>
      const speakBtn = document.getElementById("{btn_id}");
      speakBtn.onclick = () => {{
        EasySpeech.speak({{
          text: {escaped},
          rate: {rate},
          lang: {escaped_lang},
          voice: {escaped_voice}
        }});
      }};
    </script>
    """, height=50)
