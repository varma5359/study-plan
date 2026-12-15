def outline_agent(topic):
    """Suggest three simple learning steps for a topic."""
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("topic must be a non-empty string")

    clean_topic = topic.strip()
    return [
        f"Learn the basic concepts of {clean_topic}",
        f"Practice {clean_topic} with a small exercise",
        f"Review what you learned about {clean_topic}",
    ]


def resource_agent(topic):
    """Suggest general resource types for learning a topic."""
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("topic must be a non-empty string")

    clean_topic = topic.strip()
    return [
        f"Official documentation for {clean_topic}",
        f"A beginner tutorial about {clean_topic}",
        f"A practice exercise for {clean_topic}",
    ]


def review_agent(plan):
    """Check that a study plan contains at least one non-empty step."""
    if not isinstance(plan, list):
        raise ValueError("plan must be a list")

    has_steps = bool(plan) and all(
        isinstance(step, str) and step.strip()
        for step in plan
    )
    if has_steps:
        return {"approved": True, "feedback": "The plan has useful study steps."}
    return {"approved": False, "feedback": "Add at least one non-empty study step."}