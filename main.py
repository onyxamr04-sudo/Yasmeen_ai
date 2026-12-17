import os
import sys
from app.assistant import generate_reply
from voice.tts import text_to_speech
from ui.web_ui import start_ui

def main():
    if "--ui" in sys.argv:
        start_ui()
        return

    print("=== Yasmeen AI Assistant ===")
    print("Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            print("Yasmeen: Take care! I'm always here whenever you need me.")
            break
        reply = generate_reply(user_input)
        print(f"Yasmeen: {reply}\n")
        if os.getenv("ELEVENLABS_API_KEY") and os.getenv("ELEVENLABS_VOICE_ID"):
            if text_to_speech(reply):
                print("[Voice saved to voice/reply.mp3]\n")

if __name__ == "__main__":
    main()
