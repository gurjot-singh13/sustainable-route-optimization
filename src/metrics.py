
def calculate_metrics(
    result,
    demands,
    num_vehicles,
    vehicle_capacity,
    fuel_consumption_per_100km=8.0,
    emission_factor=2.31
):
    routes = result.get("routes", [])
    distance = result.get("total_distance", 0.0)

    total_demand = sum(demands)
    vehicles_used = len(routes)
    deployed_capacity = vehicles_used * vehicle_capacity

    total_fuel = distance * fuel_consumption_per_100km / 100
    total_emissions = total_fuel * emission_factor

    return {
        "status": result.get("status"),
        "total_distance_km": distance,
        "vehicles_used": vehicles_used,
        "total_demand": total_demand,
        "deployed_capacity": deployed_capacity,
        "capacity_utilization_percent": (
            total_demand / deployed_capacity * 100
            if deployed_capacity > 0 else 0
        ),
        "average_distance_per_vehicle_km": (
            distance / vehicles_used if vehicles_used > 0 else 0
        ),
        "estimated_fuel_liters": total_fuel,
        "estimated_co2_kg": total_emissions,
        "runtime_seconds": result.get("runtime", 0.0)
    }


def compare_results(baseline_metrics, optimized_metrics):

    baseline_distance = baseline_metrics["total_distance_km"]
    optimized_distance = optimized_metrics["total_distance_km"]

    distance_saved = baseline_distance - optimized_distance

    percentage_reduction = (
        distance_saved / baseline_distance * 100
        if baseline_distance > 0 else 0
    )

    fuel_saved = (
        baseline_metrics["estimated_fuel_liters"]
        - optimized_metrics["estimated_fuel_liters"]
    )

    emissions_saved = (
        baseline_metrics["estimated_co2_kg"]
        - optimized_metrics["estimated_co2_kg"]
    )

    return {
        "distance_saved_km": distance_saved,
        "distance_reduction_percent": percentage_reduction,
        "fuel_saved_liters": fuel_saved,
        "co2_saved_kg": emissions_saved
    }
