from enum import Enum
from typing import Literal, Optional
from pydantic import BaseModel, Field


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"


class HistoryMessage(BaseModel):
    role: MessageRole
    content: str


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1)
    history: list[HistoryMessage] = []


class AgentResponse(BaseModel):
    agent: Literal["content", "pyq", "current_affairs", "pattern"]
    content: str
    source_tags: list[str] = []


class OrchestratorResponse(BaseModel):
    answer: str
    gs_paper: Optional[str] = None
    topic: Optional[str] = None
    agent_sources: list[str] = []
