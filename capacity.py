# AI Workload Manager
# Milestone 2: Capacity Planning

def calculate_capacity(requests_per_hour, max_capacity):
    if requests_per_hour < 0 or max_capacity <= 0:
        raise ValueError("Invalid capacity input")

    usage_percentage = (
        requests_per_hour / max_capacity
    ) * 100

    if usage_percentage > 100:
        status = "OVER CAPACITY"
    elif usage_percentage >= 80:
        status = "HIGH LOAD"
    else:
        status = "NORMAL"

    return {
        "requests": requests_per_hour,
        "capacity": max_capacity,
        "usage": usage_percentage,
        "status": status
    }
