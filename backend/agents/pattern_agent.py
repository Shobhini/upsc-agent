# backend/agents/pattern_agent.py
from models.schemas import AgentResponse


async def run(query: str) -> AgentResponse:
    """
    Stub: returns mock pattern analysis response.
    Real implementation in Plan 3 (PYQ Database).
    """
    return AgentResponse(
        agent="pattern",
        content=(
            f"[STUB] Pattern analysis for: '{query}'\n\n"
            "**High frequency topics in GS2 (2013-2025):**\n"
            "- Federalism: 6 times\n"
            "- Judicial review: 5 times\n"
            "- RTI: 4 times\n\n"
            "**Gap alert:** Article 356 last appeared in 2018 — statistically due."
        ),
        source_tags=["PYQ Analysis 2013-2025"],
    )
