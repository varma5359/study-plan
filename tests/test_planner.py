import pytest

from src.planner import create_study_plan


def test_create_study_plan_returns_one_entry_per_day():
    plan = create_study_plan("Python", 3)

    assert plan == [
        "Day 1: Study Python",
        "Day 2: Study Python",
        "Day 3: Study Python",
    ]


def test_create_study_plan_trims_topic_whitespace():
    assert create_study_plan("  Python  ", 1) == ["Day 1: Study Python"]


@pytest.mark.parametrize("topic", ["", "  ", None])
def test_create_study_plan_rejects_empty_or_invalid_topic(topic):
    with pytest.raises(ValueError, match="topic"):
        create_study_plan(topic, 1)


@pytest.mark.parametrize("days", [0, -1, 1.5, True])
def test_create_study_plan_rejects_invalid_day_count(days):
    with pytest.raises(ValueError, match="days"):
        create_study_plan("Python", days)