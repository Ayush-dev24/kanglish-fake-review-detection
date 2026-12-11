"""Public hosted entry point; the desktop launcher stays local."""

import os
import uvicorn
from urllib.parse import urlsplit

from app.backend import kanglens


def create_service(public_origin):
    parsed = urlsplit(public_origin)
    host = parsed.hostname
    port = parsed.port

    if (
        not host or ":" in host or "*" in host
        or parsed.scheme not in ("http", "https")
        or parsed.username is not None
        or parsed.path not in ("", "/")
        or parsed.query or parsed.fragment
        or port == 0
        or (parsed.scheme == "http" and host not in ("127.0.0.1", "localhost"))
    ):
        raise ValueError("Invalid public origin")

    default_port = 443 if parsed.scheme == "https" else 80
    authority = f"{host}:{port}" if port and port != default_port else host

    app = kanglens.create_app(
        public_origin=f"{parsed.scheme}://{authority}"
    )

    @app.api_route("/healthz", methods=["GET", "HEAD"], include_in_schema=False)
    def service_health():
        return {"status": "serving"}

    return app


def main():
    port = int(os.environ.get("PORT", "10000"))

    if not 1 <= port <= 65535:
        raise SystemExit("PORT must be between 1 and 65535")

    origin = (
        os.environ.get("KANGLENS_PUBLIC_ORIGIN")
        or os.environ.get("RENDER_EXTERNAL_URL")
    )

    if not origin and os.environ.get("RENDER") == "true":
        raise SystemExit("Missing Render public origin")

    app = create_service(
        origin or f"http://127.0.0.1:{port}"
    )

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        access_log=False,
        proxy_headers=False,
    )


if __name__ == "__main__":
    main()