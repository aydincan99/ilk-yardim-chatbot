import os
import time
from collections import defaultdict, deque

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from starlette.middleware.base import BaseHTTPMiddleware

from .first_aid_knowledge import generate_answer

ALLOWED_ORIGINS = [
    o.strip()
    for o in os.environ.get(
        "ALLOWED_ORIGINS", "http://127.0.0.1:8000,http://localhost:8000"
    ).split(",")
    if o.strip()
]
_hits: dict[str, deque] = defaultdict(deque)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=400)


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'"
        )
        if os.environ.get("FLASK_DEBUG", "0") != "1" and request.url.scheme != "https":
            proto = request.headers.get("x-forwarded-proto", request.url.scheme)
            if proto != "https" and os.environ.get("FORCE_HTTPS", "0") == "1":
                raise HTTPException(status_code=301, detail="https-required")
        return response


app = FastAPI(title="İlk Yardım Chatbotu", version="1.1.0")
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


def _rate_ok(ip: str, limit: int = 20, window: int = 60) -> bool:
    now = time.time()
    bucket = _hits[ip]
    while bucket and now - bucket[0] > window:
        bucket.popleft()
    if len(bucket) >= limit:
        return False
    bucket.append(now)
    return True


@app.get("/", response_class=HTMLResponse)
async def root_page() -> HTMLResponse:
    with open("static/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(content=html)


@app.post("/api/chat")
async def chat(req: ChatRequest, request: Request):
    ip = (request.client.host if request.client else "local")
    if not _rate_ok(ip):
        raise HTTPException(status_code=429, detail="Çok fazla istek.")
    try:
        result = generate_answer(req.message.strip())
    except Exception:
        raise HTTPException(status_code=400, detail="İstek işlenemedi.")
    return {
        "title": result["title"],
        "answer": result["answer"],
    }


app.mount("/static", StaticFiles(directory="static"), name="static")
