import asyncio
from enum import Enum
from typing import AsyncIterator
import anthropic

from core.config import get_settings
from core.syllabus import syllabus_as_text
from models.schemas import AgentResponse, ChatRequest
from agents import content_agent, pyq_agent, current_affairs_agent, pattern_agent


class IntentType(str, Enum):
    CONTENT = "content"
    PYQ = "pyq"
    CURRENT_AFFAIRS = "current_affairs"
    PATTERN = "pattern"


# Keywords that trigger each agent
_INTENT_KEYWORDS: dict[IntentType, list[str]] = {
    IntentType.CONTENT: ["explain", "what is", "describe", "summarize", "tell me about", "notes on", "meaning of"],
    IntentType.PYQ: ["pyq", "previous year", "past question", "asked in", "show questions", "question on", "how often"],
    IntentType.CURRENT_AFFAIRS: ["news", "recent", "latest", "current affairs", "happening", "today", "this week", "this month"],
    IntentType.PATTERN: ["predict", "likely", "pattern", "trend", "frequency", "focus area", "important topics", "which topics"],
}

_AGENT_MAP = {
    IntentType.CONTENT: content_agent,
    IntentType.PYQ: pyq_agent,
    IntentType.CURRENT_AFFAIRS: current_affairs_agent,
    IntentType.PATTERN: pattern_agent,
}

_OFF_TOPIC_KEYWORDS = ["weather", "cricket score", "movie", "recipe", "joke", "stock price"]

_SYSTEM_PROMPT = f"""You are an expert UPSC Civil Services Examination preparation assistant.
You have deep knowledge of:
- The complete UPSC CSE syllabus (Prelims + Mains GS1-4 + Essay + Optional)
- How toppers (AIR 1-50) prepared and what strategies they used
- Which topics are high-frequency in PYQs
- How to write UPSC-quality answers (structure, word limits, examples, diagrams)

UPSC Syllabus Map:
{syllabus_as_text()}

Always:
1. Ground every response in the UPSC syllabus — mention which GS paper a topic belongs to
2. Structure answers in UPSC answer-writing style (Introduction → Body → Conclusion)
3. Cite sources when available (NCERT chapter, book name)
4. Flag if a topic is high-frequency in PYQs
5. Keep answers within UPSC word limits unless user asks for more detail

Never answer questions unrelated to UPSC CSE preparation. If a query is off-topic, respond:
"This agent is focused on UPSC CSE preparation. Ask me about syllabus topics, PYQs, current affairs, or answer writing strategies."
"""


def classify_intent(query: str) -> list[IntentType]:
    """
    Keyword-based intent classification.
    Returns list of IntentTypes to route to.
    Always adds PYQ when CONTENT is detected.
    Returns [] for off-topic queries.
    """
    q = query.lower()

    if any(kw in q for kw in _OFF_TOPIC_KEYWORDS):
        return []

    intents: list[IntentType] = []
    for intent, keywords in _INTENT_KEYWORDS.items():
        if any(kw in q for kw in keywords):
            intents.append(intent)

    # "Explain X" always also fetches PYQs for context
    if IntentType.CONTENT in intents and IntentType.PYQ not in intents:
        intents.append(IntentType.PYQ)

    # Default: if nothing matched, treat as content query
    if not intents:
        intents = [IntentType.CONTENT, IntentType.PYQ]

    return intents


def select_agents(intents: list[IntentType]) -> list:
    """Return agent modules for the given intents."""
    return [_AGENT_MAP[intent] for intent in intents if intent in _AGENT_MAP]


async def run_agents_parallel(query: str, intents: list[IntentType]) -> list[AgentResponse]:
    """Call all relevant sub-agents concurrently."""
    agents = select_agents(intents)
    tasks = [agent.run(query) for agent in agents]
    return await asyncio.gather(*tasks)


def _build_synthesis_prompt(query: str, agent_responses: list[AgentResponse]) -> str:
    """Build the prompt that asks Claude to synthesize sub-agent outputs."""
    sections = []
    for resp in agent_responses:
        sections.append(f"=== {resp.agent.upper()} AGENT ===\n{resp.content}")

    combined = "\n\n".join(sections)
    return (
        f"User query: {query}\n\n"
        f"Sub-agent outputs:\n{combined}\n\n"
        "Synthesize the above into one coherent, well-structured UPSC-style response. "
        "Use clear headings. Include source tags where available. "
        "End with 'GS Paper: [paper]' and 'Topic: [topic]' on separate lines."
    )


async def stream_response(request: ChatRequest) -> AsyncIterator[str]:
    """
    Main orchestrator entrypoint. Yields streamed text chunks.
    """
    settings = get_settings()
    client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key.get_secret_value())

    intents = classify_intent(request.message)

    if not intents:
        yield "This agent is focused on UPSC CSE preparation. Ask me about syllabus topics, PYQs, current affairs, or answer writing strategies."
        return

    try:
        # Run sub-agents in parallel
        agent_responses = await run_agents_parallel(request.message, intents)
    except Exception as e:
        yield f"[Error] Failed to retrieve information: {e}"
        return

    # Build conversation history for Claude
    history_messages = [
        {"role": msg.role.value, "content": msg.content}
        for msg in request.history[-(settings.max_history_turns):]
    ]

    synthesis_prompt = _build_synthesis_prompt(request.message, agent_responses)
    history_messages.append({"role": "user", "content": synthesis_prompt})

    try:
        # Stream Claude's synthesis
        async with client.messages.stream(
            model=settings.claude_model,
            max_tokens=2048,
            system=_SYSTEM_PROMPT,
            messages=history_messages,
        ) as stream:
            async for text in stream.text_stream:
                yield text
    except Exception as e:
        yield f"[Error] Failed to generate response: {e}"
