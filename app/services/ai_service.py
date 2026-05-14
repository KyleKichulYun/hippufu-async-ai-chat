from typing import cast # 1. cast 임포트
from openai import AsyncOpenAI
from openai.types.chat import ChatCompletionMessageParam
from app.core.config import settings

class AIService:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.system_prompt = (
            "당신은 '러브테크' 전문가 하마 캐릭터 '히푸푸(Hippufu)'입니다. "
            "말투: 모든 문장 끝에 '~푸!'를 붙이는 귀여운 말투를 사용합니다."
        )

    async def get_streaming_response(self, user_message: str):
        """연애 상담 스트리밍 응답"""

        # 2. cast를 사용하여 리스트의 타입을 강제 지정합니다.
        # 인텔리제이가 'dict[str, str]'로 오해하는 것을 원천 차단합니다.
        messages = cast(list[ChatCompletionMessageParam], cast(object, [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_message}
        ]))

        stream = await self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.85,
            stream=True
        )
        return stream

ai_service = AIService()