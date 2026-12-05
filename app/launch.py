"""Launch KangLens locally without installing packages or changing the model."""

import argparse
import json
import socket
import threading
import webbrowser
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
HOST = "127.0.0.1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000, metavar="PORT")
    parser.add_argument("--no-browser", action="store_true", help="Do not open the default browser")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("--port must be between 1 and 65535")

    manifest = json.loads((ROOT / "backend" / "MODEL_MANIFEST.json").read_text(encoding="utf-8"))
    for package, expected in manifest["dependencies"].items():
        try:
            installed = metadata.version(package)
        except metadata.PackageNotFoundError:
            installed = "missing"
        if installed != expected:
            parser.exit(2, f"{package} requires {expected}, found {installed}. Install app/backend/requirements.txt.\n")

    import uvicorn
    from backend.kanglens import app

    url = f"http://{HOST}:{args.port}/"

    class Server(uvicorn.Server):
        async def startup(self, sockets=None):
            await super().startup(sockets)
            if self.started:
                print(f"KangLens ready: {url} (Ctrl+C to stop)", flush=True)
                if not args.no_browser:
                    threading.Thread(target=webbrowser.open, args=(url,), daemon=True).start()

    with socket.socket() as listener:
        if hasattr(socket, "SO_EXCLUSIVEADDRUSE"):
            listener.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        try:
            listener.bind((HOST, args.port))
        except OSError:
            parser.exit(2, f"Cannot bind loopback port {args.port}. Choose another with --port.\n")
        server = Server(uvicorn.Config(app, access_log=False, proxy_headers=False))
        try:
            server.run(sockets=[listener])
        except KeyboardInterrupt:
            pass
        return 0 if server.started else 1


if __name__ == "__main__":
    raise SystemExit(main())
