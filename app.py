from flask import Flask, request, jsonify, send_from_directory
import requests
import base64
import os
from datetime import datetime

app = Flask(__name__)

ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
YASMEEN_VOICE_ID = os.getenv("YASMEEN_VOICE_ID", "")
MODEL_ID = "eleven_multilingual_v2"

def generate_reply_text(msg: str) -> tuple[str, str | None]:
    text_lower = msg.lower()
    if any(w in msg for w in ["नमस्ते", "प्रणाम"]) or any(w in text_lower for w in ["hello", "hi", "hey"]):
        return ("नमस्ते! मैं यास्मीन हूँ। बताइए, आज मैं आपकी कैसे सहायता करूँ?", None)
    if "नाम" in msg:
        return ("मेरा नाम यास्मीन है। मैं आपका व्यक्तिगत AI असिस्टेंट हूँ और आपकी मदद के लिए यहाँ हूँ।", None)
    if "समय" in msg or "time" in text_lower:
        return (f"अभी का समय {datetime.now().strftime('%I:%M %p')} है। क्या कोई और जानकारी चाहिए?", None)
    if "youtube" in text_lower or "यूट्यूब" in msg:
        return ("ज़रूर, YouTube खोलने के लिए नीचे दिया गया लिंक इस्तेमाल करें।", "https://www.youtube.com")
    if "google" in text_lower or "गूगल" in msg:
        return ("ज़रूर, Google खोलने के लिए नीचे दिया गया लिंक इस्तेमाल करें।", "https://www.google.com")
    return (f"मैंने आपका संदेश सुना: \"{msg}\"। बताइए, आगे मैं क्या मदद करूँ?", None)

def text_to_speech_b64(text: str):
    if not ELEVENLABS_API_KEY or not YASMEEN_VOICE_ID:
        return None
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{YASMEEN_VOICE_ID}"
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json",
        "Accept": "audio/mpeg"
    }
    payload = {
        "text": text,
        "model_id": MODEL_ID
    }
    try:
        r = requests.post(url, json=payload, headers=headers, timeout=20)
        if r.status_code == 200:
            return base64.b64encode(r.content).decode("utf-8")
    except Exception:
        pass
    return None

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/ask", methods=["POST"])
def ask():
    msg = (request.json or {}).get("message", "").strip()
    if not msg:
        return jsonify({"reply": "कृपया कुछ लिखें ताकि मैं आपकी मदद कर सकूँ।", "audio_b64": None, "url": None})
    reply, url = generate_reply_text(msg)
    audio_b64 = text_to_speech_b64(reply)
    return jsonify({"reply": reply, "audio_b64": audio_b64, "url": url})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
