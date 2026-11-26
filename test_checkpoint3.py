
from src.distance import create_distance_matrix
from src.baseline import nearest_neighbor_routes
from src.optimizer import solve_cvrp
from src.metrics import calculate_metrics, compare_results


locations = [
    (28.6139, 77.2090),
    (28.5355, 77.3910),
    (28.4595, 77.0266),
    (28.4089, 77.3170),
    (28.5744, 77.3560),
    (28.6304, 77.2177),
    (28.4744, 77.5040),
    (28.5245, 77.1855),
    (28.4450, 77.0420),
    (28.5820, 77.3100),
    (28.4960, 77.2580)
]

demands = [2, 3, 4, 2, 3, 1, 2, 3, 1, 2]

num_vehicles = 3
vehicle_capacity = 10

matrix = create_distance_matrix(locations)


baseline = nearest_neighbor_routes(
    matrix, demands, num_vehicles, vehicle_capacity
)

optimized = solve_cvrp(
    matrix, demands, num_vehicles, vehicle_capacity, 10
)

baseline_metrics = calculate_metrics(
    baseline, demands, num_vehicles, vehicle_capacity
)

optimized_metrics = calculate_metrics(
    optimized, demands, num_vehicles, vehicle_capacity
)

comparison = compare_results(
    baseline_metrics, optimized_metrics
)


print("BASELINE METRICS")
for key, value in baseline_metrics.items():
    print(f"{key}: {value}")

print("\nOPTIMIZED METRICS")
for key, value in optimized_metrics.items():
    print(f"{key}: {value}")

print("\nCOMPARISON")
for key, value in comparison.items():
    print(f"{key}: {value}")


assert baseline["status"] == "success"
assert optimized["status"] == "success"

assert baseline_metrics["vehicles_used"] <= num_vehicles
assert optimized_metrics["vehicles_used"] <= num_vehicles

assert 0 <= baseline_metrics["capacity_utilization_percent"] <= 100
assert 0 <= optimized_metrics["capacity_utilization_percent"] <= 100

assert baseline_metrics["estimated_fuel_liters"] >= 0
assert optimized_metrics["estimated_fuel_liters"] >= 0

assert baseline_metrics["estimated_co2_kg"] >= 0
assert optimized_metrics["estimated_co2_kg"] >= 0

assert abs(
    optimized_metrics["estimated_co2_kg"]
    - optimized_metrics["estimated_fuel_liters"] * 2.31
) < 1e-9

print("\nAll Checkpoint 3 tests passed!")
