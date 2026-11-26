
import time
from ortools.constraint_solver import pywrapcp, routing_enums_pb2


def solve_cvrp(distance_matrix, demands, num_vehicles, vehicle_capacity,
                time_limit_seconds=10):

    start_time = time.perf_counter()

    n = len(demands)

    if num_vehicles <= 0 or vehicle_capacity <= 0:
        return {
            "status": "invalid_configuration",
            "routes": [],
            "total_distance": 0.0,
            "runtime": time.perf_counter() - start_time
        }

    if any(demand < 0 for demand in demands):
        return {
            "status": "invalid_demands",
            "routes": [],
            "total_distance": 0.0,
            "runtime": time.perf_counter() - start_time
        }

    if any(demand > vehicle_capacity for demand in demands):
        return {
            "status": "infeasible",
            "routes": [],
            "total_distance": 0.0,
            "runtime": time.perf_counter() - start_time
        }

    if sum(demands) > num_vehicles * vehicle_capacity:
        return {
            "status": "infeasible",
            "routes": [],
            "total_distance": 0.0,
            "runtime": time.perf_counter() - start_time
        }

    # Convert distances to integer meters for solver costs.
    distance_matrix_int = [
        [int(round(distance * 1000)) for distance in row]
        for row in distance_matrix
    ]

    manager = pywrapcp.RoutingIndexManager(
        len(distance_matrix_int),
        num_vehicles,
        0
    )

    routing = pywrapcp.RoutingModel(manager)

    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)

        return distance_matrix_int[from_node][to_node]

    distance_callback_index = routing.RegisterTransitCallback(
        distance_callback
    )

    routing.SetArcCostEvaluatorOfAllVehicles(distance_callback_index)

    def demand_callback(index):
        node = manager.IndexToNode(index)

        if node == 0:
            return 0

        return demands[node - 1]

    demand_callback_index = routing.RegisterUnaryTransitCallback(
        demand_callback
    )

    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,
        [vehicle_capacity] * num_vehicles,
        True,
        "Capacity"
    )

    search_parameters = pywrapcp.DefaultRoutingSearchParameters()

    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )

    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )

    search_parameters.time_limit.seconds = time_limit_seconds

    solution = routing.SolveWithParameters(search_parameters)

    runtime = time.perf_counter() - start_time

    if solution is None:
        return {
            "status": "no_solution",
            "routes": [],
            "total_distance": 0.0,
            "runtime": runtime
        }

    routes = []
    total_distance = 0.0

    for vehicle_id in range(num_vehicles):

        index = routing.Start(vehicle_id)
        route = [0]
        route_distance = 0

        while not routing.IsEnd(index):

            next_index = solution.Value(routing.NextVar(index))

            route_distance += routing.GetArcCostForVehicle(
                index, next_index, vehicle_id
            )

            index = next_index

            if not routing.IsEnd(index):
                route.append(manager.IndexToNode(index))

        route.append(0)

        if len(route) > 2:
            routes.append(route)
            total_distance += route_distance

    return {
        "status": "success",
        "routes": routes,
        "total_distance": total_distance / 1000,
        "runtime": runtime
    }
