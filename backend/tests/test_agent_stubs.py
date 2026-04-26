import pytest
from agents import content_agent, pyq_agent, current_affairs_agent, pattern_agent
from models.schemas import AgentResponse


async def test_content_agent_returns_agent_response():
    result = await content_agent.run("federalism")
    assert isinstance(result, AgentResponse)
    assert result.agent == "content"
    assert "federalism" in result.content
    assert len(result.source_tags) > 0


async def test_pyq_agent_returns_agent_response():
    result = await pyq_agent.run("federalism")
    assert isinstance(result, AgentResponse)
    assert result.agent == "pyq"
    assert len(result.source_tags) > 0


async def test_current_affairs_agent_returns_agent_response():
    result = await current_affairs_agent.run("agriculture")
    assert isinstance(result, AgentResponse)
    assert result.agent == "current_affairs"


async def test_pattern_agent_returns_agent_response():
    result = await pattern_agent.run("GS3")
    assert isinstance(result, AgentResponse)
    assert result.agent == "pattern"


async def test_pyq_get_frequency_returns_dict():
    result = await pyq_agent.get_frequency("federalism")
    assert isinstance(result, dict)
    assert "topic" in result
    assert "count" in result
    assert "trend" in result
