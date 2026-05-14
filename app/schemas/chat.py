# app/schemas/chat.py
from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="사용자의 질문 메시지")

class ChatResponse(BaseModel):
    reply: str = Field(..., description="AI의 응답 메시지")
