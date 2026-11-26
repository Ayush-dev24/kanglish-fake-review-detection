"""Local backend adapter. Start with python -m uvicorn api:app --host 127.0.0.1 --no-access-log."""
from contextlib import asynccontextmanager
import json
from typing import Literal
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field, StrictStr
from screening import ROOT, VERSION, load, screen


class Review(BaseModel):
    model_config=ConfigDict(extra="forbid")
    text: StrictStr=Field(max_length=8000)


class Batch(BaseModel):
    model_config=ConfigDict(extra="forbid")
    reviews:list[Review]=Field(min_length=1,max_length=32)


class Validation(BaseModel):
    eligible_for_diagnostic_score:bool


class Result(BaseModel):
    model_version:str
    status:Literal["insufficient_evidence"]
    diagnostic_direction:Literal["fake_like","genuine_like"]|None
    fake_like:float|None
    genuine_like:float|None
    calibrated_confidence:float|None
    input_validation:Validation
    abstention_reasons:list[str]


class Error(BaseModel):
    error:str


ERRORS={413:{"model":Error,"description":"Request body exceeds 262144 bytes"},
        422:{"model":Error,"description":"Invalid request structure or limits"}}


class BodyLimit:
    def __init__(self,app):self.app=app
    async def __call__(self,scope,receive,send):
        if scope["type"]!="http" or scope["method"]!="POST":
            return await self.app(scope,receive,send)
        body=bytearray()
        while True:
            msg=await receive()
            if msg["type"]=="http.disconnect":return
            chunk=msg.get("body",b"")
            if len(body)+len(chunk)>262144:
                return await JSONResponse({"error":"payload_too_large"},413)(scope,receive,send)
            body.extend(chunk)
            if not msg.get("more_body"):break
        async def replay():
            return {"type":"http.request","body":bytes(body),"more_body":False}
        await self.app(scope,replay,send)


@asynccontextmanager
async def lifespan(app):
    app.state.candidate=load()
    yield
    app.state.candidate=None


app=FastAPI(title="GESIS-980 review veracity research",version=VERSION,lifespan=lifespan,docs_url=None,redoc_url=None)
app.add_middleware(BodyLimit)


@app.exception_handler(RequestValidationError)
async def invalid(req,exc):
    return JSONResponse({"error":"invalid_request"},422)


@app.get("/health")
def health():return {"status":"ready","model_version":VERSION}


@app.get("/model-info")
def info():return {"model_version":VERSION,"target":"source_review_veracity","operational_decisions_enabled":False,"threshold":.8}


@app.get("/research-metrics")
def metrics():return json.loads((ROOT/"metrics.json").read_text())


@app.post("/screen",response_model=Result,responses=ERRORS)
def single(body:Review,request:Request):return screen(request.app.state.candidate,body.text)


@app.post("/screen-batch",response_model=list[Result],responses=ERRORS)
def batch(body:Batch,request:Request):
    return [screen(request.app.state.candidate,r.text) for r in body.reviews]
