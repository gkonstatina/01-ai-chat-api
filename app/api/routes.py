from fastapi import APIRouter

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

    reply = service.get_response(request.message)

    return ChatResponse(
        response=reply
    )