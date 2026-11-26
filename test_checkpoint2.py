
import pandas as pd

from src.distance import create_distance_matrix
from src.baseline import nearest_neighbor_routes
from src.optimizer import solve_cvrp


# Depot followed by 10 delivery locations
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

distance_matrix = create_distance_matrix(locations)


def validate_routes(routes, demands, vehicle_capacity):
    visited = []

    for route in routes:
        assert route[0] == 0
        assert route[-1] == 0

        customers = route[1:-1]
        visited.extend(customers)

        load = sum(demands[customer - 1] for customer in customers)

        assert load <= vehicle_capacity

    assert sorted(visited) == list(range(1, len(demands) + 1))


# Test 1: Baseline
baseline_result = nearest_neighbor_routes(
    distance_matrix,
    demands,
    num_vehicles,
    vehicle_capacity
)

print("Baseline status:", baseline_result["status"])
print("Baseline routes:", baseline_result["routes"])
print("Baseline distance:", round(baseline_result["total_distance"], 2), "km")

assert baseline_result["status"] == "success"

validate_routes(
    baseline_result["routes"],
    demands,
    vehicle_capacity
)

print("Baseline validation passed")


# Test 2: OR-Tools
optimized_result = solve_cvrp(
    distance_matrix,
    demands,
    num_vehicles,
    vehicle_capacity,
    time_limit_seconds=10
)

print("\nOR-Tools status:", optimized_result["status"])
print("Optimized routes:", optimized_result["routes"])
print("Optimized distance:", round(optimized_result["total_distance"], 2), "km")

assert optimized_result["status"] == "success"

validate_routes(
    optimized_result["routes"],
    demands,
    vehicle_capacity
)

print("OR-Tools validation passed")


# Test 3: Capacity violation
infeasible_result = solve_cvrp(
    distance_matrix,
    demands,
    2,
    5
)

assert infeasible_result["status"] == "infeasible"

print("\nInfeasible capacity test passed")


# Test 4: Baseline also respects capacity
assert baseline_result["status"] == "success"

for route in baseline_result["routes"]:
    load = sum(demands[node - 1] for node in route[1:-1])
    assert load <= vehicle_capacity

print("Baseline capacity validation passed")


print("\nAll Checkpoint 2 tests passed!")
