import pytest
from models.schemas import ChatRequest, AgentResponse, OrchestratorResponse, MessageRole


def test_chat_request_valid():
    req = ChatRequest(message="Explain cooperative federalism", history=[])
    assert req.message == "Explain cooperative federalism"
    assert req.history == []


def test_chat_request_requires_message():
    with pytest.raises(Exception):
        ChatRequest()


def test_agent_response_structure():
    resp = AgentResponse(agent="content", content="Some content", source_tags=["Laxmikanth Ch4"])
    assert resp.agent == "content"
    assert resp.content == "Some content"
    assert resp.source_tags == ["Laxmikanth Ch4"]


def test_orchestrator_response_structure():
    resp = OrchestratorResponse(
        answer="Final merged answer",
        gs_paper="GS2",
        topic="Federalism",
        agent_sources=["content", "pyq"],
    )
    assert resp.gs_paper == "GS2"
    assert len(resp.agent_sources) == 2


def test_message_role_enum():
    assert MessageRole.USER == "user"
    assert MessageRole.ASSISTANT == "assistant"
