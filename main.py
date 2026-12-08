# AI Workload Manager
# Milestone 1: Model Selection
from capacity import calculate_capacity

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
def main():
    tasks = [
        {"name": "Translation", "complexity": "simple"},
        {"name": "Document Analysis", "complexity": "moderate"},
        {"name": "Complex Reasoning", "complexity": "complex"}
    ]

    print("=== AI WORKLOAD MANAGER ===")

    for task in tasks:
        model = select_model(task["complexity"])

        print(f"\nTask: {task['name']}")
        print(f"Model: {model['model']}")
        print(f"Reason: {model['reason']}")

    report = calculate_capacity(
        requests_per_hour=250,
        max_capacity=300
    )

    print("\n=== CAPACITY REPORT ===")
    print(f"Requests: {report['requests']}")
    print(f"Capacity: {report['capacity']}")
    print(f"Usage: {report['usage']:.2f}%")
    print(f"Status: {report['status']}")


if __name__ == "__main__":
    main()
