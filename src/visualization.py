
import folium


def create_route_map(locations, routes, depot_name="Depot"):
    depot = locations[0]

    map_object = folium.Map(
        location=depot,
        zoom_start=12,
        control_scale=True
    )

    folium.Marker(
        depot,
        popup=depot_name,
        tooltip=depot_name,
        icon=folium.Icon(color="red", icon="home")
    ).add_to(map_object)

    for customer_index in range(1, len(locations)):
        folium.Marker(
            locations[customer_index],
            popup=f"Customer {customer_index}",
            tooltip=f"Customer {customer_index}",
            icon=folium.Icon(color="blue", icon="info-sign")
        ).add_to(map_object)

    colors = [
        "blue", "green", "purple", "orange",
        "darkred", "darkblue", "darkgreen",
        "cadetblue", "pink", "gray"
    ]

    for route_index, route in enumerate(routes):
        route_coordinates = [
            locations[node] for node in route
        ]

        folium.PolyLine(
            route_coordinates,
            color=colors[route_index % len(colors)],
            weight=5,
            opacity=0.8,
            tooltip=f"Vehicle {route_index + 1}"
        ).add_to(map_object)

    return map_object
