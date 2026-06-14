import anthropic
from fastapi import FastAPI
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    answer: str
    model: str
    latency_ms: int


app = FastAPI()

client = anthropic.Anthropic()


@app.post("/chat")
async def chat(request: ChatRequest):
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1000,
        messages=[{"role": "user", "content": request.message}],
    )
    return message
