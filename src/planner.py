def create_study_plan(topic, days):
    """Create a simple day-by-day study plan for a topic."""
    if not isinstance(topic, str) or not topic.strip():
        raise ValueError("topic must be a non-empty string")
    if isinstance(days, bool) or not isinstance(days, int) or days < 1:
        raise ValueError("days must be a positive integer")

    clean_topic = topic.strip()
    return [
        f"Day {day}: Study {clean_topic}"
        for day in range(1, days + 1)
    ]