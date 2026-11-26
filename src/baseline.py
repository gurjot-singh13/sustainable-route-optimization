
import time


def nearest_neighbor_routes(distance_matrix, demands, num_vehicles, vehicle_capacity):
    """
    Capacity-aware Nearest Neighbor baseline.

    Node 0 is the depot.
    Nodes 1..n are customers.

    Returns route information and total distance.
    """

    start_time = time.perf_counter()

    n = len(demands)
    unvisited = set(range(1, n + 1))
    routes = []
    total_distance = 0.0

    # A customer individually exceeding vehicle capacity
    if any(demand > vehicle_capacity for demand in demands):
        return {
            "status": "infeasible",
            "routes": [],
            "total_distance": 0.0,
            "unserved_customers": list(range(1, n + 1)),
            "runtime": time.perf_counter() - start_time
        }

    for _ in range(num_vehicles):

        if not unvisited:
            break

        route = [0]
        current_node = 0
        current_load = 0

        while unvisited:

            feasible_customers = [
                customer for customer in unvisited
                if current_load + demands[customer - 1] <= vehicle_capacity
            ]

            if not feasible_customers:
                break

            next_customer = min(
                feasible_customers,
                key=lambda customer: distance_matrix[current_node][customer]
            )

            route.append(next_customer)
            total_distance += distance_matrix[current_node][next_customer]

            current_load += demands[next_customer - 1]
            unvisited.remove(next_customer)
            current_node = next_customer

        if len(route) > 1:
            total_distance += distance_matrix[current_node][0]
            route.append(0)
            routes.append(route)

    runtime = time.perf_counter() - start_time

    return {
        "status": "success" if not unvisited else "incomplete",
        "routes": routes,
        "total_distance": float(total_distance),
        "unserved_customers": sorted(unvisited),
        "runtime": runtime
    }
