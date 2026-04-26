# backend/agents/content_agent.py
from models.schemas import AgentResponse


async def run(query: str) -> AgentResponse:
    """
    Stub: returns mock content response.
    Real implementation in Plan 2 (Knowledge Base Ingestion).
    """
    return AgentResponse(
        agent="content",
        content=(
            f"[STUB] Content explanation for: '{query}'\n\n"
            "**Key Points:**\n"
            "- Point 1 from NCERT\n"
            "- Point 2 from Laxmikanth\n"
            "- Point 3 from standard books\n\n"
            "**UPSC Angle:** This topic appears in GS2."
        ),
        source_tags=["NCERT Class 11", "Laxmikanth Ch4"],
    )
