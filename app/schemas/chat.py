"""
Pydantic models for chat/chatbot
"""
from pydantic import BaseModel


class ChatRequest(BaseModel):
    """Request model for chat messages"""
    message: str
    user_id: str


class ChatResponse(BaseModel):
    """Response model for chat messages"""
    response: str
