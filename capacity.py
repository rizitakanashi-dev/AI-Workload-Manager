# AI Workload Manager
# Milestone 2: Capacity Planning

def calculate_capacity(request_per_hour, max_capacity):
    usage_percentage = (request_per_hour / max_capacity) * 100

    if usage_percentage > 100:
        status = "OVER CAPACITY"

    elif usage_percentage >= 80:
        status = "HIGH LOAD"

    else:
        status = "NORMAL"

    return {
            "requests": request_per_hour,
            "capacity": max_capacity,
            "usage": usage_percentage,
            "status": status
            }

# Example
result = calculate_capacity(
    request_per_hour=250,
    max_capacity=300
)

print("Capacity Report")
print("----------------")
print(f"Requests: {result['requests']}")
print(f"Max Capacity: {result['capacity']}")
print(f"Usage: {result['usage']:.2f}%")
print(f"Status: {result['status']}")
