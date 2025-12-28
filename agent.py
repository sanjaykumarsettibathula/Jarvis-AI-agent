import requests
import os
from state import state
from dotenv import load_dotenv
load_dotenv()


GEMINI_KEY = os.getenv("GEMINI_API_KEY")
BASE = "https://generativelanguage.googleapis.com/v1beta"

MODEL = "models/gemini-2.5-flash"  # we will auto-fix later

def ask_gemini(task):
    url = f"{BASE}/{MODEL}:generateContent?key=" + GEMINI_KEY

    prompt = f"""
You are a planner for a Windows AI assistant.

Convert the user request into high level actions like:

OPEN_APP(app)
CLOSE_APP(app)
SEND_WHATSAPP(name, message)
TYPE(text)
SWITCH_APP(app)

User request:
{task}

Only output steps.
"""

    data = {
        "contents": [{"parts":[{"text": prompt}]}]
    }

    res = requests.post(url, json=data).json()

    if "candidates" not in res:
        return []

    text = res["candidates"][0]["content"]["parts"][0]["text"]
    return text.split("\n")
