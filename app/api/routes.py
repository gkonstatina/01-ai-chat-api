from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService


router = APIRouter(
    prefix="/api",
    tags=["Chat"]
)

service = ChatService()


@router.get("/")
def home():
    return {
        "message": "Welcome to AI Chat API!"
    }


@router.get("/health")
def health():
    return {
        "status": "OK"
    }


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        reply = service.get_response(request.message)

        return ChatResponse(
            response=reply
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/chat/stream")
def chat_stream(request: ChatRequest):

    return StreamingResponse(
        service.get_response_stream(request.message),
        media_type="text/plain"
    )