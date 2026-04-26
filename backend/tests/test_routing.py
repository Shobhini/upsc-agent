from core.syllabus import SYLLABUS_MAP, get_paper_for_topic


def test_syllabus_map_has_all_papers():
    papers = set(SYLLABUS_MAP.values())
    assert "GS1" in papers
    assert "GS2" in papers
    assert "GS3" in papers
    assert "GS4" in papers
    assert "Essay" in papers


def test_get_paper_for_known_topic():
    assert get_paper_for_topic("federalism") == "GS2"
    assert get_paper_for_topic("climate change") == "GS3"
    assert get_paper_for_topic("ethics") == "GS4"


def test_get_paper_for_unknown_topic():
    assert get_paper_for_topic("completely unknown xyz") is None


def test_topic_lookup_is_case_insensitive():
    assert get_paper_for_topic("Federalism") == "GS2"
    assert get_paper_for_topic("ETHICS") == "GS4"
