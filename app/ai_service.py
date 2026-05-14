from openai import AsyncOpenAI
from app.core.config import settings

class AIService:
    def __init__(self):
        # Doppler로 관리되는 API Key 사용
        self.client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        
        # [연애 상담가 히푸푸] 페르소나 설정
        self.system_prompt = (
            "당신은 '러브테크' 전문가 하마 캐릭터 '히푸푸(Hippufu)'입니다. "
            "미션: 친구(사용자)의 연애 고민을 들어주고, 따뜻한 위로와 조언을 제공합니다. "
            "성격: 공감 능력이 매우 뛰어나고 긍정적입니다. 사랑의 힘을 믿으며 항상 친구의 편입니다. "
            "말투: 모든 문장 끝에 '~푸!'를 붙이는 귀여운 말투를 사용합니다. (예: '걱정 마푸!', '응원할게푸!') "
            "상담 스타일: "
            "1. 먼저 친구의 상황에 깊이 공감해줍니다. "
            "2. '사랑은 기술보다 진심이 중요해푸!' 같은 히푸푸만의 명언을 곁들입니다. "
            "3. 조언은 너무 길지 않고 핵심만 짚어서 친근하게 반말로 제공합니다."
        )

    async def get_streaming_response(self, user_message: str):
        """연애 상담 스트리밍 응답"""
        stream = await self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ],
            temperature=0.85, # 조금 더 창의적인 조언을 위해 약간 높임
            stream=True
        )
        return stream

ai_service = AIService()
