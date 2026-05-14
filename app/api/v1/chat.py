# app/api/v1/chat.py
import json
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from app.services.ai_service import ai_service
from app.schemas.chat import ChatRequest

router = APIRouter()

@router.post("/chat/stream")
async def chat_stream(request: ChatRequest):
    """
    히푸푸 연애 상담사와의 실시간 스트리밍 채팅 API
    """
    async def event_generator():
        try:
            # AI 서비스로부터 스트림 객체 획득
            stream = await ai_service.get_streaming_response(request.message)

            async for chunk in stream:
                # OpenAI API의 델타 값을 추출
                content = chunk.choices[0].delta.content
                if content:
                    # 클라이언트에서 다루기 쉽게 JSON 포맷으로 전달하거나 
                    # 순수 텍스트(SSE 표준)로 전달할 수 있습니다.
                    # 여기서는 표준 SSE 포맷인 'data: <내용>\n\n'을 사용합니다.
                    yield f"data: {json.dumps({'text': content}, ensure_ascii=False)}\n\n"

            # 스트림 종료 시그널 (Optional)
            yield "data: [DONE]\n\n"

        except Exception as e:
            # 예외 처리: 에러 상황도 SSE 포맷으로 전달
            error_msg = f"에러가 발생했푸! 다시 시도해줘푸: {str(e)}"
            yield f"data: {json.dumps({'error': error_msg}, ensure_ascii=False)}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no" # Nginx 등 프록시에서의 버퍼링 방지 (매우 중요)
        }
    )