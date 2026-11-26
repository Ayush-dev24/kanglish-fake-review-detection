"""Extended backend adapter for the GESIS-980 research application.
Start with: python -m uvicorn api:app --host 127.0.0.1 --no-access-log
Wraps the frozen screening module (read-only) and adds a normalization diagnostic endpoint.
"""
from contextlib import asynccontextmanager
import json
import re
import unicodedata
from typing import Literal
from fastapi import FastAPI, Request
from starlette.middleware.trustedhost import TrustedHostMiddleware
from fastapi.exceptions import RequestValidationError
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, ConfigDict, Field, StrictStr

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import screening  # frozen module, read-only


class Review(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: StrictStr = Field(max_length=8000)


class Batch(BaseModel):
    model_config = ConfigDict(extra="forbid")
    reviews: list[Review] = Field(min_length=1, max_length=32)


class Validation(BaseModel):
    eligible_for_diagnostic_score: bool


class Result(BaseModel):
    model_config = ConfigDict(extra="forbid")
    model_version: str
    status: Literal["insufficient_evidence"]
    diagnostic_direction: Literal["fake_like", "genuine_like"] | None
    fake_like: float | None
    genuine_like: float | None
    calibrated_confidence: float | None
    input_validation: Validation
    abstention_reasons: list[str]


class NormalizedToken(BaseModel):
    original: str
    normalized: str | None
    tag: str
    reason: str
    changed: bool


class NormalizationDiagnostic(BaseModel):
    model_version: str
    input_text: str
    normalized_text: str
    total_tokens: int
    changed_tokens: int
    tokens: list[NormalizedToken]


class Error(BaseModel):
    error: str


ERRORS = {
    413: {"model": Error, "description": "Request body exceeds 262144 bytes"},
    422: {"model": Error, "description": "Invalid request structure or limits"},
}


class BodyLimit:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "POST":
            return await self.app(scope, receive, send)
        body = bytearray()
        while True:
            msg = await receive()
            if msg["type"] == "http.disconnect":
                return
            chunk = msg.get("body", b"")
            if len(body) + len(chunk) > 262144:
                return await JSONResponse({"error": "payload_too_large"}, 413)(scope, receive, send)
            body.extend(chunk)
            if not msg.get("more_body"):
                break

        async def replay():
            return {"type": "http.request", "body": bytes(body), "more_body": False}

        await self.app(scope, replay, send)


WORDS = re.compile(r"[\w]+(?:[-.][\w]+)*")

# Phase 4 language tags, replicated for the diagnostic endpoint
KANNADA_LEXICON = set("tumba swalpa illa ide idu aadre matte nanu nanna nanage chennagide nodi bekagide beku agide madide madbeku madidre agutte olle olleyadu maadide aagide maadbeku maadidre aagutte chenagide thumba".split())
ENGLISH_LEXICON = set("battery camera display phone screen mobile iphone samsung galaxy apple google pixel oneplus moto nokia redmi memory storage price quality fast charging sound speaker bluetooth wifi sim usb gb mb tb mm kg fps hz mah mp android ram processor pro max ultra good bad poor excellent best worst".split())
AMBIGUOUS = set("bar case on in light fit super ok no".split())
RULES = {
    "maadide": "madide",
    "aagide": "agide",
    "maadbeku": "madbeku",
    "maadidre": "madidre",
    "aagutte": "agutte",
    "chenagide": "chennagide",
    "thumba": "tumba",
}


def classify_token(token):
    low = token.lower()
    has_digit = any(c.isdigit() for c in token)
    has_hyphen = "-" in token

    if low in AMBIGUOUS:
        return "ambiguous", "retain in context"
    if has_digit or has_hyphen:
        return "protected", "number or identifier"
    if low in ENGLISH_LEXICON:
        return "english", "protected lexicon"
    # English base + Kannada suffix
    for suf in ("alli", "inda", "ge", "na", "annu"):
        if low.endswith(suf) and low[:-len(suf)] in ENGLISH_LEXICON:
            return "mixed", "English base and candidate Kannada suffix; preserve boundary"
    if low in KANNADA_LEXICON:
        if low in RULES:
            if token.islower():
                return "kannada", "candidate lacks Kannada context"
            return "kannada", "candidate lacks context"
        return "kannada", "recognised"
    return "unknown", "unclassified"


def normalize_text(text):
    matches = list(WORDS.finditer(text))
    tokens = [m[0] for m in matches]
    pieces = []
    end = 0
    token_details = []

    for i, m in enumerate(matches):
        token = m[0]
        context_tokens = [t.lower() for t in tokens[max(0, i - 4):i]] + [t.lower() for t in tokens[i + 1:i + 5]]
        tag, reason = classify_token(token)
        replacement = token
        changed = False

        if tag == "kannada" and token.islower() and token.lower() in RULES:
            # Only normalize if another Kannada token is within 4 tokens (context rule)
            if any(t in KANNADA_LEXICON for t in context_tokens):
                replacement = RULES[token.lower()]
                changed = True
                reason = "unvalidated candidate with Kannada context"

        pieces.append(text[end:m.start()])
        pieces.append(replacement)
        end = m.end()

        token_details.append(NormalizedToken(
            original=token,
            normalized=replacement if changed else None,
            tag=tag,
            reason=reason,
            changed=changed,
        ))

    pieces.append(text[end:])
    normalized = "".join(pieces)
    return normalized, token_details


@asynccontextmanager
async def lifespan(app):
    try:
        app.state.candidate = screening.load()
    except (OSError, ValueError):
        app.state.candidate = None
    yield
    app.state.candidate = None


app = FastAPI(title="Kanglish review veracity research", version=screening.VERSION, lifespan=lifespan, docs_url=None, redoc_url=None)
app.add_middleware(BodyLimit)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost","127.0.0.1","testserver"])

@app.middleware("http")
async def private_response(request, call_next):
    if request.method == "POST" and request.url.path in ("/screen","/screen-batch") and request.app.state.candidate is None:
        response = JSONResponse({"error":"model_unavailable"},503)
    else:
        response = await call_next(request)
    response.headers["Cache-Control"]="no-store"
    response.headers["Referrer-Policy"]="no-referrer"
    response.headers["X-Content-Type-Options"]="nosniff"
    response.headers["Content-Security-Policy"]="default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:; frame-ancestors 'none'; base-uri 'none'; form-action 'none'"
    return response

# Serve the SPA frontend for non-API paths
frontend_dir = Path(__file__).resolve().parent.parent / "frontend"
INDEX_HTML = (frontend_dir / "index.html").read_text(encoding="utf-8")


@app.get("/", response_class=HTMLResponse)
def serve_frontend():
    return HTMLResponse(content=INDEX_HTML)


@app.exception_handler(RequestValidationError)
async def invalid(req, exc):
    return JSONResponse({"error": "invalid_request"}, 422)


@app.get("/health")
def health(request: Request):
    if request.app.state.candidate is None:
        return JSONResponse({"status":"unavailable","model_version":screening.VERSION},503)
    return {"status": "ready", "model_version": screening.VERSION}


@app.get("/model-info")
def info():
    return {"model_version": screening.VERSION, "target": "source_review_veracity", "operational_decisions_enabled": False, "threshold": 0.8}


@app.get("/research-metrics")
def metrics():
    return json.loads((Path(__file__).resolve().parent / "metrics.json").read_text())


@app.post("/normalization-diagnostic", response_model=NormalizationDiagnostic, responses=ERRORS)
def normalization_diagnostic(body: Review):
    text = body.text
    normalized, tokens = normalize_text(text)
    changed = sum(1 for t in tokens if t.changed)
    return {
        "model_version": screening.VERSION,
        "input_text": text,
        "normalized_text": normalized,
        "total_tokens": len(tokens),
        "changed_tokens": changed,
        "tokens": [t.model_dump() for t in tokens],
    }


@app.post("/screen", response_model=Result, responses=ERRORS)
def single(body: Review, request: Request):
    return screening.screen(request.app.state.candidate, body.text)


@app.post("/screen-batch", response_model=list[Result], responses=ERRORS)
def batch(body: Batch, request: Request):
    return [screening.screen(request.app.state.candidate, r.text) for r in body.reviews]
