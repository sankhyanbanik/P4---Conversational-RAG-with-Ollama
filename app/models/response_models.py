# app/models/response_models.py

from pydantic import BaseModel, Field
from typing import List


class QueryResponse(BaseModel):
    """
    Response model for single RAG query
    """

    answer: str = Field(
        ...,
        description="Generated answer from RAG system"
    )

    sources: List[str] = Field(
        default_factory=list,
        description="List of source citations"
    )


class ChatResponse(BaseModel):
    """
    Response model for conversational RAG
    """

    answer: str = Field(
        ...,
        description="Generated response from chat"
    )

    sources: List[str] = Field(
        default_factory=list,
        description="List of source citations"
    )


class ClearChatResponse(BaseModel):
    """
    Response model for clearing chat
    """

    message: str = Field(
        default="Chat history cleared",
        description="Status message"
    )