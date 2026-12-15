import pytest

from src.agents import outline_agent, resource_agent, review_agent


def test_outline_agent_returns_learning_steps():
    assert outline_agent("Python") == [
        "Learn the basic concepts of Python",
        "Practice Python with a small exercise",
        "Review what you learned about Python",
    ]


def test_resource_agent_returns_learning_resource_types():
    resources = resource_agent("Python")

    assert len(resources) == 3
    assert all("Python" in resource for resource in resources)


def test_review_agent_approves_non_empty_plan():
    assert review_agent(["Read the basics"])["approved"] is True


@pytest.mark.parametrize("plan", [[], ["  "], ["Read", ""]])
def test_review_agent_rejects_empty_plan_steps(plan):
    assert review_agent(plan)["approved"] is False


def test_review_agent_rejects_non_list_plan():
    with pytest.raises(ValueError, match="list"):
        review_agent("Read the basics")


@pytest.mark.parametrize("agent", [outline_agent, resource_agent])
def test_topic_agents_reject_blank_topic(agent):
    with pytest.raises(ValueError, match="topic"):
        agent(" ")
