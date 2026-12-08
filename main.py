# AI Workload Manager
# Milestone 1: Model Selection

MODEL_CONFIG = {
        "simple": {
            "model": "Gemini Flash-lite",
            "reason": "Suitable for simple and repetitive tasks"
            },
        "moderate": {
            "model": "Gemini Flash",
            "reason": "Suitable for balanced analysis tasks"
            },
        "complex": {
            "model": "Gemini Pro",
            "reason": "Suitable for complex reasoning tasks"
            }
        }

def select_model(task_complexity):
    if task_complexity not in MODEL_CONFIG:
        return "Invalis task complexity"

    selected = MODEL_CONFIG[task_complexity]

    return selected

# Example tasks
tasks = [
    {"name": "Text Translation", "complexity": "simple"},
    {"name": "Document Analysis", "complexity": "moderate"},
    {"name": "Complex Code Generation", "complexity": "complex"}
]


for task in tasks:
    result = select_model(task["complexity"])

    print(f"\nTask: {task['name']}")
    print(f"Selected Model: {result['model']}")
    print(f"Reason: {result['reason']}")
