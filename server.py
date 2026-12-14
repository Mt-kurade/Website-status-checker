from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlparse
from urllib.request import Request, urlopen
import json
import socket


ROOT = Path(__file__).resolve().parent


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/api/status":
            return super().do_GET()

        raw_url = parse_qs(parsed.query).get("url", [""])[0].strip()
        if not raw_url:
            return self.send_json(400, {"error": "A website URL is required."})

        if not raw_url.startswith(("http://", "https://")):
            raw_url = "https://" + raw_url

        target = urlparse(raw_url)
        if target.scheme not in ("http", "https") or not target.netloc:
            return self.send_json(400, {"error": "Please enter a valid HTTP or HTTPS URL."})

        try:
            request = Request(
                raw_url,
                headers={"User-Agent": "WebsiteStatusChecker/1.0"},
                method="GET",
            )
            with urlopen(request, timeout=12) as response:
                code = response.status
                final_url = response.geturl()
            self.send_json(200, {
                "active": 200 <= code < 400,
                "statusCode": code,
                "url": final_url,
            })
        except HTTPError as error:
            # The server answered, but an HTTP error normally means the page is unavailable.
            self.send_json(200, {
                "active": False,
                "statusCode": error.code,
                "url": raw_url,
            })
        except (URLError, socket.timeout, ValueError) as error:
            self.send_json(200, {
                "active": False,
                "statusCode": None,
                "url": raw_url,
                "message": str(error),
            })

    def send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    address = ("127.0.0.1", 8000)
    print("Website Status Checker: http://localhost:8000")
    print("Press Ctrl+C to stop.")
    ThreadingHTTPServer(address, Handler).serve_forever()
