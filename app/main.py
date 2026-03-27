from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from .first_aid_knowledge import generate_answer


app = FastAPI(title="İlk Yardım Chatbotu", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/", response_class=HTMLResponse)
async def root_page() -> HTMLResponse:
    with open("static/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    return HTMLResponse(content=html)


@app.post("/api/chat")
async def chat(req: ChatRequest):
    result = generate_answer(req.message)
    return {
        "title": result["title"],
        "answer": result["answer"],
    }


app.mount("/static", StaticFiles(directory="static"), name="static")

