"""Tiny local server for Suito Mini-HUD.

Serves the folder on http://127.0.0.1:8765 (like `python -m http.server`) and adds
POST /api/open-strava, which opens the Strava upload page in the system's
default browser (instead of inside the Chrome app window).
"""
import http.server
import os
import sys
import webbrowser
from functools import partial

HOST = "127.0.0.1"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
ROOT = os.path.dirname(os.path.abspath(__file__))
STRAVA_UPLOAD_URL = "https://www.strava.com/upload/select"
ALLOWED_ORIGINS = {f"http://{HOST}:{PORT}", f"http://localhost:{PORT}"}


def open_in_default_browser(url: str) -> None:
    if hasattr(os, "startfile"):  # Windows: uses the default browser
        os.startfile(url)  # noqa: S606
    else:
        webbrowser.open(url, new=2)


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):  # noqa: N802
        if self.path.split("?")[0] != "/api/open-strava":
            self.send_error(404)
            return
        origin = self.headers.get("Origin")
        if origin and origin not in ALLOWED_ORIGINS:
            self.send_error(403)
            return
        try:
            open_in_default_browser(STRAVA_UPLOAD_URL)
        except Exception as exc:  # pragma: no cover
            self.send_error(500, str(exc))
            return
        self.send_response(204)
        self.end_headers()

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


def main() -> None:
    handler = partial(Handler, directory=ROOT)
    with http.server.ThreadingHTTPServer((HOST, PORT), handler) as httpd:
        print(f"Suito Mini-HUD running on http://{HOST}:{PORT}  (Ctrl+C to stop)")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
