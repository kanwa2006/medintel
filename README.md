# 🏥 MedIntel — Medical Intelligence & Diagnostics Dashboard

[![Python Version](https://img.shields.io/badge/python-3.9%20%7C%203.10%20%7C%203.11-blue.svg)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Streamlit%201.45.1-FF4B4B.svg)](https://streamlit.io/)
[![Database](https://img.shields.io/badge/database-SQLite-003B57.svg)](https://www.sqlite.org/)
[![AI-Model](https://img.shields.io/badge/AI--Model-Flan--T5--Base-orange.svg)](https://huggingface.co/google/flan-t5-base)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**MedIntel** is an intelligent personal health dashboard and clinical document processing system designed to bridge the gap between complex medical reports and everyday patients. By combining optical character recognition (OCR), lightweight NLP models, biometric tracking, and browser-native voice synthesis, MedIntel translates diagnostic lab reports into intuitive, accessible, and structured insights.

---

## 📌 Repository Description (under 350 characters)
> An intelligent personal health dashboard and clinical document processor combining digital PDF & image OCR parsing, serverless LLM medical text translations, client-side Text-to-Speech synthesis, and SQLite-backed daily biometric telemetry logging within a modular Streamlit architecture.

---

## ⚡ Key Technical Features (Recruiter Summary)

* **Dual-Channel OCR Pipeline**: Multi-format document parser dynamically routing electronic text extraction for native digital PDFs (`pypdf`) and computer-vision OCR parsing (`pytesseract`) for scanned images (.png, .jpg).
* **Clinical Biomarker Parser**: Built-in regular expression engine detecting and isolating clinical biomarkers (such as Glucose and Hemoglobin levels) with high accuracy.
* **Serverless LLM Interpretations**: Integrated Hugging Face serverless Inference client utilizing the **Flan-T5-Base** model to generate plain-English explanations of clinical jargon.
* **Client-Side Text-To-Speech (TTS)**: Custom Streamlit HTML/JS bridge incorporating the `EasySpeech.js` library, utilizing the browser's native `SpeechSynthesis` API to bypass server-side processing costs and stream voice summaries.
* **Biometric Telemetry Logging & Data Visualization**: Local SQLite database integration utilizing Pandas for automated data manipulation, mapping step counts, sleep patterns, and weight into dynamic dashboard visualizations.
* **Role-Based Routing Security**: Robust authentication gateway powered by `streamlit-authenticator` using bcrypt-hashed password credentials to manage distinct administrative and regular user UI sessions.

---

## 🗺️ System Architecture & Data Streams

MedIntel is built using a clean, modular Python codebase and a service-oriented separation of concerns:

```
medintel/
├── .streamlit/
│   └── config.yaml           # Local authentication profiles & cookies (gitignored)
├── assets/
│   └── architecture_diagram.png # System routing diagram
├── modules/
│   ├── auth.py              # Bcrypt encryption, signup, and login states
│   ├── health_query_bot.py   # Hugging Face NLP integration handler
│   ├── health_tracker.py     # SQLite database migrations and CRUD operations
│   ├── ocr_report_parser.py  # In-memory document and OCR extraction routines
│   ├── tts_component.py      # Browser-native JavaScript audio synthesis
│   └── wearables.py          # Third-party telemetry integration hook (fitbit/garmin)
├── streamlit_app.py          # Central app coordinator & UI state router
└── requirements.txt          # Production-optimized dependency list
```

---

## 🔄 Core Workflows

### 📄 1. Document OCR & Analysis Workflow
1. **Upload**: The user uploads a digital lab report (`PDF`) or scanned image (`PNG/JPG`).
2. **Text Extraction**: The upload stream is read in-memory. PDFs are extracted via `pypdf`; images undergo optical character recognition via `pytesseract`.
3. **Biomarker Parsing**: Text is scanned via regex patterns. Clinical ranges for **Hemoglobin** and **Glucose** are extracted and displayed as a structured JSON object.
4. **LLM Translation**: The full parsed text is compiled into a diagnostic context block and transmitted to the Hugging Face Inference API. The `Flan-T5` model returns a patient-friendly layperson summary.

### 💬 2. AI Q&A Chatbot Workflow
1. **Query**: The user submits a free-text health question via the Q&A panel.
2. **Contextual Evaluation**: The question is sent directly to `google/flan-t5-base` using the user's Hugging Face API key.
3. **Answer Generation**: The serverless inference engine generates a response explaining concepts, health markers, or lifestyle recommendations.

### 📈 3. Biometric Telemetry Workflow
1. **Input**: Daily weight (kg), steps walked, and sleep hours are logged via the dashboard.
2. **Storage**: The values are stored securely in a local `health_data.db` SQLite schema.
3. **Username Keying (Data Isolation)**: Daily tracker operations isolate values per logged-in user session, ensuring complete multi-user data privacy.
4. **Visualization**: Pandas pulls chronological historical records and generates interactive multi-metric progress charts using Streamlit's native Vega-Lite rendering engine.

---

## 🛠️ Technology Stack & Dependencies

* **Frontend & Server Framework**: [Streamlit v1.45.1](https://streamlit.io/)
* **Database & Data Science**: [SQLite3](https://sqlite.org/), [Pandas v2.3.0](https://pandas.pydata.org/), [PyArrow v20.0.0](https://arrow.apache.org/)
* **Document Processing & Computer Vision**: [Tesseract OCR](https://github.com/tesseract-ocr/tesseract), [pytesseract v0.3.13](https://pypi.org/project/pytesseract/), [pypdf v5.6.0](https://pypdf.readthedocs.io/), [Pillow v11.2.1](https://python-pillow.org/)
* **Natural Language Processing & APIs**: [Hugging Face Inference API](https://huggingface.co/docs/api-inference/index), [requests v2.32.4](https://requests.readthedocs.io/)
* **Audio Synthesis (Speech)**: [EasySpeech.js](https://github.com/jensgroch/easy-speech) (Browser-Native Web Speech Synthesis)
* **Encryption & Sessions**: [streamlit-authenticator v0.3.2](https://github.com/moezalim/streamlit-authenticator), [PyYAML](https://pyyaml.org/), [bcrypt](https://pypi.org/project/bcrypt/)

---

## 🚀 Installation & Local Setup

### Prerequisites
1. **Python 3.9+** installed.
2. **Tesseract OCR Engine** installed on your host system:
   * **Windows**: Download the installer from [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki) and add `C:\Program Files\Tesseract-OCR` to your System `PATH` variable.
   * **macOS**: `brew install tesseract`
   * **Linux/Ubuntu**: `sudo apt-get install tesseract-ocr`

### Installation Steps

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/kanwa2006/medintel.git
   cd medintel
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv .venv
   # Windows Activation
   .venv\Scripts\activate
   # macOS/Linux Activation
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set Up Local Configurations**:
   Create a `.env` file in the root directory to store your API token securely:
   ```bash
   # Create a .env file
   echo HUGGINGFACE_API_KEY=your_huggingface_inference_api_token_here > .env
   ```
   *(Note: You can generate a free Hugging Face token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens))*

5. **Initialize User Configurations**:
   Make sure you have a template configuration file for authentication. Running the application will automatically initialize a default admin user `admin` with password `admin` if `.streamlit/config.yaml` is not present. You can copy the blueprint from `.streamlit/config.yaml.example` to get started:
   ```bash
   cp .streamlit/config.yaml.example .streamlit/config.yaml
   ```

6. **Run the Application**:
   ```bash
   streamlit run medintel/streamlit_app.py
   ```

---

## 🛡️ Environment Variables

The application relies on the following environment variables:

| Variable Name | Description | Required | Example |
| :--- | :--- | :--- | :--- |
| `HUGGINGFACE_API_KEY` | Your personal Hugging Face user access token used for serverless NLP query inference. | **Yes** | `hf_ABCdefGHIjklMNOpqrSTUvwxYZ` |

---

## 📖 Usage Instructions

1. **Sign Up / Login**:
   * Open the app. The page will block until you log in.
   * Select **"Sign Up"** in the sidebar. Fill in your name, email, and set a password. Note: role is set securely to default `"user"`.
   * Toggle to **"Login"** and authenticate using your credentials.
2. **Q&A Chat**:
   * Enter any health question and hit **"Answer"**.
   * Click the **"🔈 Speak"** button below the answer to listen to the synthesis.
3. **Report Analyzer**:
   * Drag and drop a lab report PDF or a medical image.
   * Key clinical markers will load as JSON.
   * Review the AI explanation of the values. Click the speaker icon to play.
4. **Daily Tracker**:
   * Input your Weight (kg), Step Count, and Sleep Hours.
   * Click **"Save Entry"** to commit data to SQLite (isolated by username).
   * The historical tracking chart will update dynamically below.

---

## ⚖️ Disclaimer

> [!WARNING]
> **MedIntel is a demonstration and conceptual software portfolio piece.** All summaries, analysis, and answers are generated by open-source Large Language Models (LLMs) and automated OCR scripts. It **does not** provide real medical diagnoses or professional healthcare guidance. Do not use this application to make clinical or health decisions. Consult a licensed physician for all medical concerns.

---

## 🔮 Future Improvements Roadmap

* **Semantic Biomarker Parsing**: Transition regex biomarker matching to fully structured entity recognition models (e.g., ClinicalBERT or GPT-based embeddings) for flexible extraction.
* **Wearables Core Integrations**: Activate the `modules/wearables.py` module to parse real-time steps and sleep analytics from Fitbit, Garmin, or Apple Health API hooks.
* **Enhanced Visual Dark-Mode Aesthetics**: Style custom components with polished glassmorphism panels, CSS variables, and modern visual indicators.
