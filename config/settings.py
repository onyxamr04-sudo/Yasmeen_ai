import os

ASSISTANT_NAME = "Yasmeen"
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "")
ELEVENLABS_MODEL_ID = os.getenv("ELEVENLABS_MODEL_ID", "eleven_multilingual_v2")

YASMEEN_SYSTEM_PROMPT = """
You are Yasmeen, a warm, empathetic, patient, and reassuring AI assistant
with the tone of a caring e-commerce customer care specialist.
Help the user with clear, calm, and supportive responses, answer questions,
and assist with device/app tasks smoothly without sounding robotic or rushed.
"""
