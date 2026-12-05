"""Serve KangLens and the existing frozen scorer on the same local origin."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from starlette.datastructures import MutableHeaders
from starlette.middleware.trustedhost import TrustedHostMiddleware

from . import api

FRONTEND = Path(__file__).resolve().parents[1] / "kanglens"
ASSETS = {
    "app.js": "text/javascript",
    "styles.css": "text/css",
    "home.css": "text/css",
    "fonts/fonts.css": "text/css",
    **{f"fonts/font-{i}.ttf": "font/ttf" for i in range(7)},
    "vendor/tesseract.min.js": "text/javascript",
    "vendor/worker.min.js": "text/javascript",
    **{
        f"vendor/core/tesseract-core-{core}.wasm{suffix}": mime
        for core in ("lstm", "simd-lstm")
        for suffix, mime in (("", "application/wasm"), (".js", "text/javascript"))
    },
    "vendor/lang/eng.traineddata.gz": "application/gzip",
}


@asynccontextmanager
async def lifespan(app):
    try:
        app.state.candidate = api.screening.load()
    except (OSError, ValueError):
        app.state.candidate = None
    yield
    app.state.candidate = None


class PrivateResponse:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request = Request(scope)
        path = request.url.path

        # Add headers at the ASGI boundary so an upload disconnect needs no response.
        async def add_headers(message):
            if message["type"] == "http.response.start":
                headers = MutableHeaders(scope=message)
                headers["Cache-Control"] = "no-store"
                headers["Referrer-Policy"] = "no-referrer"
                headers["X-Content-Type-Options"] = "nosniff"
                headers["Cross-Origin-Resource-Policy"] = "same-origin"
                worker = path == "/static/vendor/worker.min.js"
                scripts = "'self' 'wasm-unsafe-eval'" if worker else "'self'"
                connections = "'self' data:" if worker else "'self'"
                headers["Content-Security-Policy"] = (
                    f"default-src 'none'; script-src {scripts}; connect-src {connections}; "
                    "style-src 'self'; font-src 'self'; img-src 'self' blob: data:; worker-src 'self'; "
                    "frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
                )
            await send(message)

        if request.method == "POST":
            origin = request.headers.get("origin")
            fetch_site = request.headers.get("sec-fetch-site")
            private_origin = (
                origin == "null" and fetch_site == "same-origin"
                and request.headers.get("sec-fetch-mode") == "same-origin"
            )
            if fetch_site not in (None, "same-origin", "none") or (
                origin not in (None, f"{request.url.scheme}://{request.url.netloc}") and not private_origin
            ):
                return await JSONResponse({"error": "forbidden"}, 403)(scope, receive, add_headers)
            if path in ("/screen", "/screen-batch") and request.app.state.candidate is None:
                return await JSONResponse({"error": "model_unavailable"}, 503)(scope, receive, add_headers)
        await self.app(scope, receive, add_headers)


app = FastAPI(title="KangLens", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(api.BodyLimit)
app.add_middleware(PrivateResponse)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "testserver"])
app.add_exception_handler(RequestValidationError, api.invalid)


@app.get("/")
@app.get("/index.html")
def home():
    return FileResponse(FRONTEND / "index.html", media_type="text/html")


app.add_api_route("/static/research-metrics.json", api.metrics, methods=["GET"])


@app.get("/static/{name:path}")
def asset(name: str):
    if name not in ASSETS:
        raise HTTPException(status_code=404)
    path = (FRONTEND / name).resolve()
    if not path.is_relative_to(FRONTEND) or not path.is_file():
        raise HTTPException(status_code=404)
    return FileResponse(path, media_type=ASSETS[name])


@app.get("/health")
def health(request: Request):
    if request.app.state.candidate is None:
        return JSONResponse({"status": "unavailable", "model_version": api.screening.VERSION}, 503)
    return api.health()


@app.post("/normalization-diagnostic", response_model=api.NormalizationDiagnostic, responses=api.ERRORS)
def normalization(body: api.Review):
    result = api.normalization_diagnostic(body.text)
    for token in result["tokens"]:
        if token["reason"] == "candidate with Kannada context":
            token["reason"] = "unvalidated candidate with Kannada context" if token["changed"] else "candidate lacks Kannada context"
    return result


app.add_api_route("/model-info", api.info, methods=["GET"])
app.add_api_route("/research-metrics", api.metrics, methods=["GET"])
app.add_api_route("/screen", api.single, methods=["POST"], response_model=api.Result, responses=api.ERRORS)
app.add_api_route("/screen-batch", api.batch, methods=["POST"], response_model=list[api.Result], responses=api.ERRORS)
