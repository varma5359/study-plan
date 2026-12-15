from src.agents import outline_agent, resource_agent, review_agent
from src.planner import create_study_plan


def run_study_workflow(topic, days):
    """Run the planner and learning agents for one topic."""
    schedule = create_study_plan(topic, days)
    learning_steps = outline_agent(topic)
    resources = resource_agent(topic)
    review = review_agent(learning_steps)

    return {
        "topic": topic.strip(),
        "schedule": schedule,
        "learning_steps": learning_steps,
        "resources": resources,
        "review": review,
    }
