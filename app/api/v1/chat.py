from fastapi import APIRouter, HTTPException

from app.models.chat import ChatRequest, ChatResponse
from app.services.chat_services import ChatService

router = APIRouter(
    prefix="/api/v1/chat",
    tags=["Chat"],
)

chat_service = ChatService()


@router.post(
    "/",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
) -> ChatResponse:
    """
    Ask questions about the uploaded startup documents.
    """
    try:
        answer = chat_service.ask(request.question)

        return ChatResponse(
            answer=answer,
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e),
        )