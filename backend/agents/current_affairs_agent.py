# backend/agents/current_affairs_agent.py
from models.schemas import AgentResponse


async def run(query: str) -> AgentResponse:
    """
    Stub: returns mock current affairs response.
    Real implementation in Plan 4 (News Pipeline).
    """
    return AgentResponse(
        agent="current_affairs",
        content=(
            f"[STUB] Recent news for: '{query}'\n\n"
            "**PIB (2026-04-20):** Government launches new scheme related to this topic.\n"
            "**The Hindu (2026-04-18):** Analysis of policy implications.\n\n"
            "**Syllabus Link:** GS2 → Governance → Social Justice"
        ),
        source_tags=["PIB", "The Hindu"],
    )
