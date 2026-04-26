"""
UPSC AI Agent — Sub-agent package.

All sub-agent modules must expose:
    async def run(query: str) -> AgentResponse

This interface is called by the orchestrator via:
    agent.run(query)  # where agent is a module imported from this package
"""

from models.schemas import AgentResponse  # re-export for convenience

__all__ = ["AgentResponse"]
