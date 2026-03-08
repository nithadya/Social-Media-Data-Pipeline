from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class ChatSendMessage(BaseModel):
    message: str
    session_id: Optional[str] = None


class ChatMessageResponse(BaseModel):
    id: str
    role: str
    content: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ChatResponse(BaseModel):
    session_id: str
    reply: ChatMessageResponse


class ChatHistoryResponse(BaseModel):
    session_id: str
    messages: list[ChatMessageResponse]


class ChatSessionListResponse(BaseModel):
    sessions: list[dict]
