from pydantic import BaseModel,Field


class ChatRequest(BaseModel):

    """
    Request model for chat.
    """

    question: str = Field(
        min_length=1,
        description="Question about the uploaded startup documents",
    )


class ChatResponse(BaseModel):
    """
    Response model for chat.
    """

    answer: str