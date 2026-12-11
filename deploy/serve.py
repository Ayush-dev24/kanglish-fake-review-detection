"""Password-protected hosted entry point; the desktop launcher stays local."""

import os
from base64 import b64encode
from secrets import compare_digest
from urllib.parse import urlsplit

import uvicorn
from fastapi.responses import JSONResponse
from starlette.datastructures import Headers

from app.backend import kanglens


class HostedAccess:
    def __init__(self, app, credential):
        self.app = app
        self.credential = credential

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and not (
            scope["path"] == "/healthz" and scope["method"] in ("GET", "HEAD")
        ):
            value = Headers(scope=scope).get("authorization", "")
            scheme, _, token = value.encode("latin-1").partition(b" ")
            if scheme.lower() != b"basic" or not compare_digest(token, self.credential):
                response = JSONResponse(
                    {"error": "authentication_required"}, status_code=401,
                    headers={"WWW-Authenticate": 'Basic realm="KangLens"', "Cache-Control": "no-store"},
                )
                await response(scope, receive, send)
                return
        await self.app(scope, receive, send)


def create_service(public_origin, password):
    if len(password) < 24 or not (password.isascii() and password.isprintable()):
        raise ValueError("KANGLENS_ACCESS_PASSWORD must contain at least 24 printable ASCII characters")
    parsed = urlsplit(public_origin)
    host = parsed.hostname
    port = parsed.port
    if (not host or ":" in host or "*" in host or parsed.scheme not in ("http", "https")
            or parsed.username is not None or parsed.path not in ("", "/") or parsed.query or parsed.fragment
            or port == 0 or (parsed.scheme == "http" and host not in ("127.0.0.1", "localhost"))):
        raise ValueError("Use an HTTPS public origin, or HTTP on loopback for local Docker")
    default_port = 443 if parsed.scheme == "https" else 80
    authority = f"{host}:{port}" if port and port != default_port else host
    app = kanglens.create_app(public_origin=f"{parsed.scheme}://{authority}")
    app.add_middleware(HostedAccess, credential=b64encode(f"kanglens:{password}".encode("ascii")))

    @app.api_route("/healthz", methods=["GET", "HEAD"], include_in_schema=False)
    def service_health():
        return {"status": "serving"}

    return app


def main():
    port = int(os.environ.get("PORT", "10000"))
    if not 1 <= port <= 65535:
        raise SystemExit("PORT must be between 1 and 65535")
    origin = os.environ.get("KANGLENS_PUBLIC_ORIGIN") or os.environ.get("RENDER_EXTERNAL_URL")
    if not origin and os.environ.get("RENDER") == "true":
        raise SystemExit("Missing Render public origin")
    app = create_service(origin or f"http://127.0.0.1:{port}", os.environ.get("KANGLENS_ACCESS_PASSWORD", ""))
    uvicorn.run(app, host="0.0.0.0", port=port, access_log=False, proxy_headers=False)


if __name__ == "__main__":
    main()
