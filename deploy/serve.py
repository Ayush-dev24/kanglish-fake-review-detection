
"""Hosted entry point with optional password protection."""

import os
import logging
from base64 import b64encode
from secrets import compare_digest
from urllib.parse import urlsplit

import uvicorn
from fastapi.responses import JSONResponse
from starlette.datastructures import Headers

from app.backend import kanglens

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("kanglens.hosted")


class HostedAccess:
    def __init__(self, app, credential):
        self.app = app
        self.credential = credential

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and not (
            scope["path"] == "/healthz"
            and scope["method"] in ("GET", "HEAD")
        ):
            value = Headers(scope=scope).get("authorization", "")
            scheme, _, token = value.encode("latin-1").partition(b" ")

            if (
                scheme.lower() != b"basic"
                or not compare_digest(token, self.credential)
            ):
                response = JSONResponse(
                    {"error": "authentication_required"},
                    status_code=401,
                    headers={
                        "WWW-Authenticate": 'Basic realm="KangLens"',
                        "Cache-Control": "no-store",
                    },
                )
                await response(scope, receive, send)
                return

        elif scope["type"] == "websocket":
            await send({"type": "websocket.close", "code": 1008})
            return

        await self.app(scope, receive, send)


def create_service(public_origin, password="", public_mode=False):
    if not public_mode:
        if not password:
            raise ValueError(
                "Missing KANGLENS_ACCESS_PASSWORD. "
                "Set a password or explicitly enable KANGLENS_PUBLIC_MODE."
            )

        if len(password) < 12 or not (
            password.isascii() and password.isprintable()
        ):
            raise ValueError(
                "KANGLENS_ACCESS_PASSWORD must contain "
                "at least 12 printable ASCII characters"
            )

    parsed = urlsplit(public_origin)
    host = parsed.hostname
    port = parsed.port

    if (
        not host
        or ":" in host
        or "*" in host
        or parsed.scheme not in ("http", "https")
        or parsed.username is not None
        or parsed.path not in ("", "/")
        or parsed.query
        or parsed.fragment
        or port == 0
        or (
            parsed.scheme == "http"
            and host not in ("127.0.0.1", "localhost")
        )
    ):
        raise ValueError(
            "Use an HTTPS public origin, "
            "or HTTP on loopback for local Docker"
        )

    default_port = 443 if parsed.scheme == "https" else 80
    authority = (
        f"{host}:{port}"
        if port and port != default_port
        else host
    )

    app = kanglens.create_app(
        public_origin=f"{parsed.scheme}://{authority}"
    )

    if public_mode:
        logger.warning(
            "KangLens is running in PUBLIC MODE. "
            "Authentication is disabled."
        )
    else:
        credential = b64encode(
            f"kanglens:{password}".encode("ascii")
        )
        app.add_middleware(
            HostedAccess,
            credential=credential,
        )
        logger.info("KangLens password protection enabled.")

    @app.api_route(
        "/healthz",
        methods=["GET", "HEAD"],
        include_in_schema=False,
    )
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

    password = os.environ.get("KANGLENS_ACCESS_PASSWORD", "")

    public_mode = (
        os.environ.get("KANGLENS_PUBLIC_MODE", "false")
        .strip()
        .lower()
        in ("true", "1", "yes")
    )

    app = create_service(
        public_origin=origin or f"http://127.0.0.1:{port}",
        password=password,
        public_mode=public_mode,
    )

    logger.info("Starting KangLens on port %s", port)

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=port,
        access_log=False,
        proxy_headers=False,
    )


if __name__ == "__main__":
    main()
