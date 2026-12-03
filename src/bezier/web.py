import os
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def main() -> None:
    port = int(os.environ.get("PORT", "8000"))
    static_dir = Path(__file__).resolve().parent / "static"
    handler = partial(SimpleHTTPRequestHandler, directory=str(static_dir))

    try:
        with ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
            print(f"Bezier Studio is running at http://localhost:{port}")
            print("Press Ctrl+C to stop the server.")
            server.serve_forever()
    except OSError as error:
        raise SystemExit(
            f"Could not start on port {port}. Try another port, for example: "
            f"PORT=8001 uv run bezier ({error})"
        ) from error