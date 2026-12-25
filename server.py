#!/usr/bin/env python3
"""GharBaat — Call Family More.

One-screen voice messages across languages for families, built on Sarvam AI:
  Saaras (speech-to-text) -> Mayura (translate) -> Bulbul (text-to-speech)

Run:  SARVAM_API_KEY=<your key> python3 server.py   then open http://localhost:8000
No third-party dependencies: Python standard library only.
"""
import json
import os
import urllib.error
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SARVAM_BASE = "https://api.sarvam.ai"
API_KEY = os.environ.get("SARVAM_API_KEY", "")
STATIC_DIR = Path(__file__).parent / "static"


def sarvam_post(path, body, content_type):
    """POST to Sarvam with the subscription key; return (status, bytes)."""
    request = urllib.request.Request(
        f"{SARVAM_BASE}{path}",
        data=body,
        headers={"Content-Type": content_type, "api-subscription-key": API_KEY},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()
    except (urllib.error.URLError, TimeoutError):
        return 502, b'{"error": "Sarvam API unreachable, please try again"}'


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(STATIC_DIR), **kwargs)

    def log_message(self, fmt, *args):  # keep the console quiet
        pass

    def _send_json(self, status, payload_bytes):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload_bytes)))
        self.end_headers()
        self.wfile.write(payload_bytes)

    def do_GET(self):
        if self.path == "/healthz":
            body = json.dumps({"ok": True, "api_key_set": bool(API_KEY)}).encode()
            self._send_json(200, body)
            return
        super().do_GET()

    def do_POST(self):
        routes = {
            "/api/speech-to-text": "/speech-to-text",   # Saaras
            "/api/translate": "/translate",              # Mayura
            "/api/text-to-speech": "/text-to-speech",    # Bulbul
        }
        if self.path not in routes:
            self._send_json(404, b'{"error": "not found"}')
            return
        if not API_KEY:
            self._send_json(500, b'{"error": "SARVAM_API_KEY is not set on the server"}')
            return
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        status, payload = sarvam_post(
            routes[self.path], body, self.headers.get("Content-Type", "application/json")
        )
        self._send_json(status, payload)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"GharBaat running at http://localhost:{port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
