# modules/health_query_bot.py

import requests
import os
from dotenv import load_dotenv

# Load local environment variables if available
load_dotenv()

# ✅ Free model — no subscription needed
API_URL = "https://api-inference.huggingface.co/models/google/flan-t5-base"

HEADERS = {
    "Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY')}"
}

def ask_medical_question(question: str) -> str:
    payload = {
        "inputs": question
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()
        data = response.json()

        if isinstance(data, list) and "generated_text" in data[0]:
            return data[0]["generated_text"]
        else:
            return "⚠️ Couldn't parse the response from the AI model."

    except requests.exceptions.HTTPError as e:
        if response.status_code == 402:
            return "❌ API quota exceeded even for the free model — try a different free model or wait a bit."
        elif response.status_code == 503:
            return "⏳ Model is loading. Please wait a few seconds and try again."
        elif response.status_code == 404:
            return "❌ Model not found. Please check the model name in the API URL."
        elif response.status_code == 401:
            return "❌ Invalid API Key. Please check your Hugging Face token."
        elif response.status_code == 429:
            return "🚫 Rate limit exceeded. Please wait before sending more questions."
        else:
            return f"❌ HTTP Error: {response.status_code} - {response.text}"

    except Exception as e:
        return f"❌ An unexpected error occurred: {str(e)}"
