import os
import requests
from config.settings import ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID, ELEVENLABS_MODEL_ID

def text_to_speech(text: str, output_path: str = "voice/reply.mp3") -> bool:
    if not ELEVENLABS_API_KEY or not ELEVENLABS_VOICE_ID:
        print("Error: ELEVENLABS_API_KEY or ELEVENLABS_VOICE_ID is not set.")
        return False

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}"
    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": ELEVENLABS_API_KEY,
    }
    payload = {
        "text": text,
        "model_id": ELEVENLABS_MODEL_ID,
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }

    response = requests.post(url, json=payload, headers=headers, timeout=30)
    if response.status_code == 200:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "wb") as f:
            f.write(response.content)
        return True
    else:
        print(f"ElevenLabs Error {response.status_code}: {response.text}")
        return False
