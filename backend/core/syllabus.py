from typing import Optional

# Maps lowercase topic keywords → GS paper
# This is injected into the Orchestrator system prompt
SYLLABUS_MAP: dict[str, str] = {
    # GS1 — Indian Heritage, History, Geography
    "ancient history": "GS1",
    "medieval history": "GS1",
    "modern history": "GS1",
    "world history": "GS1",
    "art and culture": "GS1",
    "indian culture": "GS1",
    "geography": "GS1",
    "physical geography": "GS1",
    "indian geography": "GS1",
    "world geography": "GS1",
    "indian society": "GS1",
    "social issues": "GS1",
    "women empowerment": "GS1",
    "urbanization": "GS1",
    "population": "GS1",
    "communalism": "GS1",
    "regionalism": "GS1",
    "secularism": "GS1",
    "globalization": "GS1",
    # GS2 — Governance, Polity, Constitution, Social Justice, IR
    "constitution": "GS2",
    "polity": "GS2",
    "federalism": "GS2",
    "cooperative federalism": "GS2",
    "parliament": "GS2",
    "judiciary": "GS2",
    "fundamental rights": "GS2",
    "directive principles": "GS2",
    "local government": "GS2",
    "panchayati raj": "GS2",
    "governance": "GS2",
    "e-governance": "GS2",
    "civil services": "GS2",
    "social justice": "GS2",
    "health": "GS2",
    "education": "GS2",
    "poverty": "GS2",
    "hunger": "GS2",
    "international relations": "GS2",
    "foreign policy": "GS2",
    "bilateral relations": "GS2",
    "international organizations": "GS2",
    # GS3 — Technology, Economy, Environment, Security, Disaster
    "economy": "GS3",
    "economic development": "GS3",
    "agriculture": "GS3",
    "msp": "GS3",
    "food security": "GS3",
    "irrigation": "GS3",
    "land reforms": "GS3",
    "infrastructure": "GS3",
    "investment": "GS3",
    "science and technology": "GS3",
    "space": "GS3",
    "biotechnology": "GS3",
    "cybersecurity": "GS3",
    "environment": "GS3",
    "climate change": "GS3",
    "biodiversity": "GS3",
    "disaster management": "GS3",
    "internal security": "GS3",
    "money laundering": "GS3",
    # GS4 — Ethics, Integrity, Aptitude
    "ethics": "GS4",
    "integrity": "GS4",
    "attitude": "GS4",
    "aptitude": "GS4",
    "emotional intelligence": "GS4",
    "public administration ethics": "GS4",
    "probity": "GS4",
    "corruption": "GS4",
    "case study": "GS4",
    # Essay
    "essay": "Essay",
    "philosophical": "Essay",
}


def get_paper_for_topic(topic: str) -> Optional[str]:
    """Return the GS paper for a given topic keyword (case-insensitive)."""
    return SYLLABUS_MAP.get(topic.lower())


def syllabus_as_text() -> str:
    """Return syllabus map as readable text for injection into system prompts."""
    sections: dict[str, list[str]] = {}
    for topic, paper in SYLLABUS_MAP.items():
        sections.setdefault(paper, []).append(topic)

    lines = []
    for paper in ["GS1", "GS2", "GS3", "GS4", "Essay"]:
        if paper in sections:
            lines.append(f"{paper}: {', '.join(sections[paper])}")
    return "\n".join(lines)
