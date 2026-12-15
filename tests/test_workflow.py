import pytest

from src.workflow import run_study_workflow


def test_run_study_workflow_combines_planner_and_agents():
    result = run_study_workflow("Python", 2)

    assert result["topic"] == "Python"
    assert len(result["schedule"]) == 2
    assert len(result["learning_steps"]) == 3
    assert len(result["resources"]) == 3
    assert result["review"]["approved"] is True


@pytest.mark.parametrize(
    ("topic", "days"),
    [("", 2), ("Python", 0)],
)
def test_run_study_workflow_rejects_invalid_input(topic, days):
    with pytest.raises(ValueError):
        run_study_workflow(topic, days)
