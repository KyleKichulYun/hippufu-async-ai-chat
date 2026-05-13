# Hippufu Async AI Chat 🚀

대규모 트래픽 환경을 고려하여 설계된 비동기 AI 채팅 백엔드 시스템입니다. 
'히푸푸(Hippufu)' 캐릭터 페르소나를 기반으로 한 LLM 챗봇 서버로, 사용자 응답 대기 시간을 최소화하고 안정적인 확장이 가능하도록 구축되었습니다.

## 🎯 핵심 아키텍처 및 기능 (구현 중)

- **FastAPI & SSE (Server-Sent Events):** 빠르고 끊김 없는 AI 텍스트 실시간 스트리밍 응답 제공
- **Message Queue (RabbitMQ):** API 서버와 LLM 처리 워커(Worker)를 분리하여 웹 서버 병목 및 블로킹 방지
- **Context Management (Redis & PostgreSQL):** 대화 컨텍스트의 빠른 캐싱 및 채팅 이력의 안정적인 영구 저장
- **Event-driven Auto-scaling (KEDA on k8s):** 트래픽 스파이크 시 큐 길이에 따른 동적 워커 노드 확장

## 📂 디렉토리 구조

```text
hippufu-async-ai-chat/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI 애플리케이션 엔트리 포인트
│   ├── api/             # API 라우터 및 엔드포인트
│   ├── core/            # 전역 설정(Config) 및 환경변수 관리
│   ├── schemas/         # Pydantic 기반 요청/응답 데이터 모델
│   └── services/        # LLM 프롬프트 처리 및 비즈니스 로직
├── .env                 # 환경변수 (Git 추적 제외)
├── .gitignore
├── requirements.txt
└── README.md