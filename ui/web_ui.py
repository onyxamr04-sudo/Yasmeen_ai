import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from app.assistant import generate_reply
from config.settings import ASSISTANT_NAME

HTML_PAGE = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{ASSISTANT_NAME} AI Assistant</title>
  <style>
    body {{ font-family: Arial, sans-serif; background: #111827; color: #f9fafb; margin: 0; padding: 16px; }}
    .box {{ max-width: 640px; margin: 0 auto; background: #1f2937; border-radius: 12px; padding: 16px; }}
    h2 {{ margin-top: 0; color: #f472b6; }}
    #chat {{ height: 340px; overflow-y: auto; background: #111827; border-radius: 8px; padding: 12px; margin-bottom: 12px; }}
    .msg {{ margin: 8px 0; line-height: 1.4; }}
    .user {{ color: #93c5fd; }}
    .bot {{ color: #fbcfe8; }}
    .row {{ display: flex; gap: 8px; }}
    input {{ flex: 1; padding: 10px; border-radius: 8px; border: 1px solid #374151; background: #111827; color: #fff; }}
    button {{ padding: 10px 16px; border-radius: 8px; border: none; background: #ec4899; color: #fff; font-weight: bold; }}
  </style>
</head>
<body>
  <div class="box">
    <h2>{ASSISTANT_NAME} — Support & Assistant</h2>
    <div id="chat"></div>
    <div class="row">
      <input id="inp" type="text" placeholder="Ask Yasmeen or type 'open url https://...' " />
      <button onclick="sendMsg()">Send</button>
    </div>
  </div>
  <script>
    async function sendMsg() {{
      const inp = document.getElementById("inp");
      const chat = document.getElementById("chat");
      const text = inp.value.trim();
      if (!text) return;
      chat.innerHTML += `<div class="msg user"><b>You:</b> ${{text}}</div>`;
      inp.value = "";
      const res = await fetch("/api/chat", {{
        method: "POST",
        headers: {{ "Content-Type": "application/json" }},
        body: JSON.stringify({{ message: text }})
      }});
      const data = await res.json();
      chat.innerHTML += `<div class="msg bot"><b>{ASSISTANT_NAME}:</b> ${{data.reply}}</div>`;
      chat.scrollTop = chat.scrollHeight;
    }}
    document.getElementById("inp").addEventListener("keydown", e => {{
      if (e.key === "Enter") sendMsg();
    }});
  </script>
</body>
</html>
"""

class YasmeenHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            body = HTML_PAGE.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/chat":
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length).decode("utf-8") if length else "{}"
            payload = json.loads(raw or "{}")
            reply = generate_reply(payload.get("message", ""))
            body = json.dumps({"reply": reply}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        return

def start_ui(host: str = "127.0.0.1", port: int = 8080):
    server = ThreadingHTTPServer((host, port), YasmeenHandler)
    print(f"{ASSISTANT_NAME} UI running at http://{host}:{port}")
    server.serve_forever()
