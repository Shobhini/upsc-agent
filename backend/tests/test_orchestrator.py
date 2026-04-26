import pytest
from agents.orchestrator import classify_intent, select_agents, IntentType
from models.schemas import ChatRequest


def test_classify_intent_content():
    intent = classify_intent("Explain cooperative federalism")
    assert IntentType.CONTENT in intent


def test_classify_intent_pyq():
    intent = classify_intent("Show me PYQs on federalism")
    assert IntentType.PYQ in intent


def test_classify_intent_current_affairs():
    intent = classify_intent("What is happening with MSP in news recently")
    assert IntentType.CURRENT_AFFAIRS in intent


def test_classify_intent_pattern():
    intent = classify_intent("Which topics are likely to appear in GS3 this year")
    assert IntentType.PATTERN in intent


def test_classify_intent_explain_includes_pyq():
    # "Explain X" should always also fetch PYQs
    intent = classify_intent("Explain Article 356")
    assert IntentType.CONTENT in intent
    assert IntentType.PYQ in intent


def test_select_agents_returns_correct_count():
    agents = select_agents([IntentType.CONTENT, IntentType.PYQ])
    assert len(agents) == 2


def test_off_topic_query_returns_no_intents():
    intent = classify_intent("What is the weather in Mumbai")
    assert intent == []
