# backend/agents/pyq_agent.py
from models.schemas import AgentResponse


async def run(query: str) -> AgentResponse:
    """
    Stub: returns mock PYQ response.
    Real implementation in Plan 3 (PYQ Database).
    """
    return AgentResponse(
        agent="pyq",
        content=(
            f"[STUB] PYQs for: '{query}'\n\n"
            "**2023 GS2 (15 marks):** Discuss the significance of cooperative federalism "
            "in India's development. (250 words)\n\n"
            "**2019 GS2 (10 marks):** Examine the role of Finance Commission in "
            "promoting cooperative federalism. (150 words)\n\n"
            "**Frequency:** Appeared 4 times in GS2 since 2013. Trend: Rising."
        ),
        source_tags=["UPSC Mains 2023", "UPSC Mains 2019"],
    )


async def get_frequency(topic: str) -> dict:
    """Stub: returns mock frequency data."""
    return {"topic": topic, "count": 4, "paper": "GS2", "trend": "rising"}
