# Beginner Study Planner

A beginner-friendly, function-based Python project that demonstrates how small
agent functions can work together to create a study plan.

The agents use clear, rule-based examples. They do not call an external
generative-AI service, so you can run the project without an API key.

## Project structure

- `src/planner.py`: creates a day-by-day study schedule.
- `src/agents.py`: provides outline, resource, and review agent functions.
- `src/workflow.py`: connects the planner and agent functions.
- `tests/`: contains the pytest tests for the functions and workflow.
- `requirements.txt`: lists the pytest dependency.

## Four phases

1. Create a basic study schedule.
2. Add separate outline, resource, and review functions.
3. Connect the functions into a study-planning workflow.
4. Document usage and verify the full test suite.

## Setup and tests

From the project directory, install the test dependency and run pytest:

```powershell
python -m pip install -r requirements.txt
python -m pytest
```

## Try the workflow

```python
from src.workflow import run_study_workflow

result = run_study_workflow("Python", 3)
print(result["schedule"])
print(result["learning_steps"])
print(result["resources"])
print(result["review"])
```

The workflow result includes the topic, schedule, learning steps, resource
suggestions, and review feedback.