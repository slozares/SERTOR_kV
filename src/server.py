#!/usr/bin/env python3
"""
SERTOR_kV — Local HTTP server and LLM proxy
============================================

Serves the SERTOR_kV HTML application on http://localhost:8001 and acts as a
proxy between the browser and external LLM providers (Anthropic Claude or
OpenAI GPT-4o) for the optional dermatoscopic image-analysis module.

The API key is held only by this local process and never transmitted to the
browser. Patient data and clinical images stay on the local machine except
when the user explicitly authorises an AI analysis.

Routes
------
  /          → menu page
  /es/       → Spanish edition
  /en/       → English edition
  POST /api/analyze-image      → Anthropic Claude
  POST /api/analyze-image-gpt  → OpenAI GPT-4o

Usage
-----
    python server.py
    python server.py --port 8001

Optional API keys are read from environment variables:
    ANTHROPIC_API_KEY   for Claude
    OPENAI_API_KEY      for GPT

Requirements
------------
Python 3.7+. Standard library only.

Copyright (c) 2026 Sergio Lozares-Cordero. MIT License.
"""
import argparse
import http.server
import json
import os
import socketserver
import sys
import threading
import webbrowser
from pathlib import Path
import urllib.request
import urllib.error

# ── Configuration ────────────────────────────────────────────────────────────

THIS_FILE = Path(__file__).resolve()
SRC_DIR = THIS_FILE.parent          # …/src/
REPO_ROOT = SRC_DIR.parent           # repository root

ES_DIR = SRC_DIR / "es"
EN_DIR = SRC_DIR / "en"

PORT_DEFAULT = 8001

ANTHROPIC_API_URL = "https://api.anthropic.com/v1/messages"
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"


# ── Menu page ────────────────────────────────────────────────────────────────

MENU_HTML = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><title>SERTOR_kV</title>
<style>
  body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;
       background:#0A1628;color:#fff;margin:0;display:flex;align-items:center;
       justify-content:center;min-height:100vh;padding:20px;box-sizing:border-box}
  .container{max-width:540px;width:100%;text-align:center}
  h1{font-size:48px;margin:0 0 8px;letter-spacing:-1px}
  h1 span{color:#00B4D8}
  .tagline{color:#A0B5C8;font-size:16px;margin-bottom:48px}
  .editions{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-bottom:32px}
  .ed{background:#152D4A;border:1px solid #00B4D8;border-radius:12px;
      padding:24px;text-decoration:none;color:#fff;transition:transform .2s}
  .ed:hover{transform:translateY(-2px);background:#1a3859}
  .ed h2{margin:0 0 4px;font-size:20px;color:#00B4D8}
  .ed p{margin:0;color:#A0B5C8;font-size:13px}
  .footer{color:#4a6070;font-size:11px;margin-top:32px}
</style></head><body>
<div class="container">
  <h1>SERTOR<span>_kV</span></h1>
  <p class="tagline">Skin Evaluation tool for RadioTherapy<br>Optimisation and Research</p>
  <div class="editions">
    <a href="/es/" class="ed"><h2>Español</h2><p>Versión en castellano</p></a>
    <a href="/en/" class="ed"><h2>English</h2><p>English edition</p></a>
  </div>
  <p class="footer">Sergio Lozares-Cordero · HUMS Zaragoza · MIT License</p>
</div></body></html>"""


# ── HTTP handler ─────────────────────────────────────────────────────────────


class SertorHandler(http.server.SimpleHTTPRequestHandler):
    """Static file server + proxy for LLM API calls."""

    def do_GET(self):  # noqa: N802 (BaseHTTPRequestHandler API)
        if self.path in ("/", ""):
            self._send_html(MENU_HTML)
            return

        # Route /es/ → src/es/   and   /en/ → src/en/
        if self.path == "/es" or self.path == "/es/":
            self._serve_file(ES_DIR / "kv_rt_planner_v5.html")
            return
        if self.path == "/en" or self.path == "/en/":
            self._serve_file(EN_DIR / "kv_rt_planner_v5_EN.html")
            return

        if self.path.startswith("/es/"):
            self._serve_file(ES_DIR / self.path[4:].lstrip("/"))
            return
        if self.path.startswith("/en/"):
            self._serve_file(EN_DIR / self.path[4:].lstrip("/"))
            return

        self.send_error(404, f"Not found: {self.path}")

    def do_POST(self):  # noqa: N802
        if self.path in ("/api/analyze-image", "/api/anthropic"):
            self._proxy(ANTHROPIC_API_URL, "anthropic")
        elif self.path in ("/api/analyze-image-gpt", "/api/openai"):
            self._proxy(OPENAI_API_URL, "openai")
        else:
            self.send_error(404, f"Endpoint not found: {self.path}")

    def do_OPTIONS(self):  # noqa: N802
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers",
                         "Content-Type, x-api-key, Authorization, anthropic-version")
        self.end_headers()

    # ── Proxy ───────────────────────────────────────────────────────────

    def _proxy(self, upstream_url: str, provider: str):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length)
        try:
            payload = json.loads(body) if body else {}
        except json.JSONDecodeError:
            self._json_response(400, {"error": "Invalid JSON payload"})
            return

        # Allow API key in payload or environment
        if provider == "anthropic":
            key = payload.pop("api_key", "") or os.environ.get("ANTHROPIC_API_KEY", "")
            if not key:
                self._json_response(401, {"error": "Missing Anthropic API key"})
                return
            headers = {
                "Content-Type": "application/json",
                "anthropic-version": "2023-06-01",
                "x-api-key": key,
            }
        else:  # openai
            key = payload.pop("api_key", "") or os.environ.get("OPENAI_API_KEY", "")
            if not key:
                self._json_response(401, {"error": "Missing OpenAI API key"})
                return
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {key}",
            }

        req = urllib.request.Request(
            upstream_url,
            data=json.dumps(payload).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self.send_header("Content-Type",
                                 resp.headers.get("Content-Type", "application/json"))
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
        except urllib.error.HTTPError as e:
            data = e.read()
            self.send_response(e.code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except Exception as e:  # noqa: BLE001
            self._json_response(502, {"error": f"Upstream error: {type(e).__name__}: {e}"})

    # ── Helpers ─────────────────────────────────────────────────────────

    def _send_html(self, html: str):
        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(body)

    def _serve_file(self, path: Path):
        if not path.exists() or not path.is_file():
            self.send_error(404, f"File not found: {path.name}")
            return
        try:
            with open(path, "rb") as f:
                data = f.read()
        except OSError as e:
            self.send_error(500, f"Cannot read {path.name}: {e}")
            return
        ctype = "text/html; charset=utf-8"
        if path.suffix == ".css":
            ctype = "text/css"
        elif path.suffix == ".js":
            ctype = "application/javascript"
        elif path.suffix in (".png", ".jpg", ".jpeg", ".webp", ".gif"):
            ctype = "image/" + path.suffix[1:].replace("jpg", "jpeg")
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def _json_response(self, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        sys.stderr.write(f"[SERTOR_kV] {fmt % args}\n")


# ── Main entrypoint ──────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(description="SERTOR_kV local server")
    parser.add_argument("--port", type=int, default=PORT_DEFAULT,
                        help=f"Port to listen on (default {PORT_DEFAULT})")
    parser.add_argument("--no-browser", action="store_true",
                        help="Do not open the browser automatically")
    args = parser.parse_args()

    if not ES_DIR.exists():
        print(f"ERROR: Spanish source folder not found at {ES_DIR}", file=sys.stderr)
        sys.exit(1)
    if not EN_DIR.exists():
        print(f"ERROR: English source folder not found at {EN_DIR}", file=sys.stderr)
        sys.exit(1)

    socketserver.TCPServer.allow_reuse_address = True

    print("=" * 60)
    print(" SERTOR_kV — local server")
    print("=" * 60)
    print(f" Menu:     http://localhost:{args.port}/")
    print(f" Spanish:  http://localhost:{args.port}/es/")
    print(f" English:  http://localhost:{args.port}/en/")
    print()
    print(" Optional AI module: set ANTHROPIC_API_KEY or OPENAI_API_KEY")
    print(" in the environment, or enter the key in the Admin tab.")
    print()
    print(" Press Ctrl-C to stop.")
    print("=" * 60)
    print()

    if not args.no_browser:
        def _open():
            webbrowser.open(f"http://localhost:{args.port}/")
        threading.Timer(0.6, _open).start()

    try:
        with socketserver.TCPServer(("127.0.0.1", args.port), SertorHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server. Goodbye.")


if __name__ == "__main__":
    main()
