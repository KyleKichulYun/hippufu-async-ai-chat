from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.ai_service import ai_service
from pydantic import BaseModel

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    async def event_generator():
        stream = await ai_service.get_streaming_response(request.message)
        async for chunk in stream:
            content = chunk.choices[0].delta.content
            if content:
                # SSE 포맷: "data: <내용>\n\n"
                yield f"data: {content}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")
