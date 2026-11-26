
import streamlit as st
import pandas as pd
import time

from streamlit_folium import st_folium

from src.distance import create_distance_matrix
from src.data_processor import (
    validate_delivery_data,
    validate_vehicle_configuration
)
from src.baseline import nearest_neighbor_routes
from src.optimizer import solve_cvrp
from src.metrics import calculate_metrics, compare_results
from src.visualization import create_route_map


st.set_page_config(
    page_title="Sustainable Route Optimization",
    page_icon="🚚",
    layout="wide"
)

st.title("🚚 Sustainable Route & Delivery Optimization")
st.caption(
    "Capacity-constrained last-mile delivery route optimization "
    "with comparative and sustainability analysis."
)

st.sidebar.header("Configuration")

num_vehicles = st.sidebar.number_input(
    "Number of vehicles",
    min_value=1,
    max_value=50,
    value=3,
    step=1
)

vehicle_capacity = st.sidebar.number_input(
    "Capacity per vehicle",
    min_value=1,
    max_value=10000,
    value=10,
    step=1
)

fuel_consumption = st.sidebar.number_input(
    "Fuel consumption (L/100 km)",
    min_value=0.1,
    max_value=100.0,
    value=8.0,
    step=0.1
)

emission_factor = st.sidebar.number_input(
    "CO₂ emission factor (kg/L)",
    min_value=0.1,
    max_value=10.0,
    value=2.31,
    step=0.01
)

solver_time_limit = st.sidebar.slider(
    "Optimizer time limit (seconds)",
    min_value=1,
    max_value=30,
    value=5
)

st.sidebar.markdown("---")
st.sidebar.caption(
    "Distances are calculated using the Haversine formula "
    "and represent straight-line distances."
)

st.subheader("Delivery Data")

uploaded_file = st.file_uploader(
    "Upload a CSV delivery dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("data/sample_deliveries.csv")
    st.info("Using the built-in synthetic demonstration dataset.")

st.write("Dataset preview")
st.dataframe(df, use_container_width=True)

cleaned_df, validation_errors = validate_delivery_data(df)

if validation_errors:
    for error in validation_errors:
        st.error(error)
    st.stop()

total_demand = int(cleaned_df["demand"].sum())

capacity_errors = validate_vehicle_configuration(
    int(num_vehicles),
    int(vehicle_capacity),
    total_demand
)

if capacity_errors:
    for error in capacity_errors:
        st.error(error)
    st.stop()

st.success("Dataset and fleet configuration validated.")

st.subheader("Depot Configuration")

col1, col2 = st.columns(2)

with col1:
    depot_lat = st.number_input(
        "Depot latitude",
        value=28.6139,
        format="%.6f"
    )

with col2:
    depot_lon = st.number_input(
        "Depot longitude",
        value=77.2090,
        format="%.6f"
    )

depot_coordinates = (depot_lat, depot_lon)

st.write(f"Total customer demand: **{total_demand}**")

if st.button("Optimize Routes", type="primary"):

    locations = [
        depot_coordinates
    ] + list(
        zip(cleaned_df["latitude"], cleaned_df["longitude"])
    )

    demands = cleaned_df["demand"].astype(int).tolist()

    with st.spinner("Calculating distance matrix..."):
        distance_matrix = create_distance_matrix(locations)

    with st.spinner("Running baseline algorithm..."):
        baseline_result = nearest_neighbor_routes(
            distance_matrix,
            demands,
            int(num_vehicles),
            int(vehicle_capacity)
        )

    with st.spinner("Running Google OR-Tools..."):
        optimized_result = solve_cvrp(
            distance_matrix,
            demands,
            int(num_vehicles),
            int(vehicle_capacity),
            int(solver_time_limit)
        )

    if baseline_result["status"] != "success":
        st.error("Baseline algorithm did not serve all customers.")
        st.write(baseline_result)
        st.stop()

    if optimized_result["status"] != "success":
        st.error("Optimizer failed to produce a complete solution.")
        st.write(optimized_result)
        st.stop()

    baseline_metrics = calculate_metrics(
        baseline_result,
        demands,
        int(num_vehicles),
        int(vehicle_capacity),
        float(fuel_consumption),
        float(emission_factor)
    )

    optimized_metrics = calculate_metrics(
        optimized_result,
        demands,
        int(num_vehicles),
        int(vehicle_capacity),
        float(fuel_consumption),
        float(emission_factor)
    )

    comparison = compare_results(
        baseline_metrics,
        optimized_metrics
    )

    st.session_state["baseline_result"] = baseline_result
    st.session_state["optimized_result"] = optimized_result
    st.session_state["baseline_metrics"] = baseline_metrics
    st.session_state["optimized_metrics"] = optimized_metrics
    st.session_state["comparison"] = comparison
    st.session_state["locations"] = locations
    st.session_state["cleaned_df"] = cleaned_df.copy()
    st.session_state["demands"] = demands
    st.session_state["depot_coordinates"] = depot_coordinates


if "optimized_result" in st.session_state:

    baseline_result = st.session_state["baseline_result"]
    optimized_result = st.session_state["optimized_result"]

    baseline_metrics = st.session_state["baseline_metrics"]
    optimized_metrics = st.session_state["optimized_metrics"]

    comparison = st.session_state["comparison"]
    locations = st.session_state["locations"]
    demands = st.session_state["demands"]

    st.divider()
    st.header("Optimization Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Baseline Distance",
        f"{baseline_metrics['total_distance_km']:.2f} km"
    )

    col2.metric(
        "Optimized Distance",
        f"{optimized_metrics['total_distance_km']:.2f} km"
    )

    col3.metric(
        "Distance Saved",
        f"{comparison['distance_saved_km']:.2f} km"
    )

    col4.metric(
        "Distance Reduction",
        f"{comparison['distance_reduction_percent']:.2f}%"
    )

    st.subheader("Sustainability Impact")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Estimated Fuel Saved",
        f"{comparison['fuel_saved_liters']:.2f} L"
    )

    col2.metric(
        "Estimated CO₂ Saved",
        f"{comparison['co2_saved_kg']:.2f} kg"
    )

    col3.metric(
        "Optimized Fleet Utilization",
        f"{optimized_metrics['capacity_utilization_percent']:.2f}%"
    )

    st.caption(
        "Fuel and emissions are estimated using the configured "
        "fuel consumption and emission factor."
    )

    st.subheader("Algorithm Comparison")

    comparison_df = pd.DataFrame({
        "Metric": [
            "Total distance (km)",
            "Vehicles used",
            "Capacity utilization (%)",
            "Estimated fuel (L)",
            "Estimated CO₂ (kg)",
            "Runtime (seconds)"
        ],
        "Nearest Neighbor": [
            baseline_metrics["total_distance_km"],
            baseline_metrics["vehicles_used"],
            baseline_metrics["capacity_utilization_percent"],
            baseline_metrics["estimated_fuel_liters"],
            baseline_metrics["estimated_co2_kg"],
            baseline_metrics["runtime_seconds"]
        ],
        "OR-Tools CVRP": [
            optimized_metrics["total_distance_km"],
            optimized_metrics["vehicles_used"],
            optimized_metrics["capacity_utilization_percent"],
            optimized_metrics["estimated_fuel_liters"],
            optimized_metrics["estimated_co2_kg"],
            optimized_metrics["runtime_seconds"]
        ]
    })

    st.dataframe(
        comparison_df.round(3),
        use_container_width=True,
        hide_index=True
    )

    distance_chart = pd.DataFrame({
        "Algorithm": ["Nearest Neighbor", "OR-Tools"],
        "Distance (km)": [
            baseline_metrics["total_distance_km"],
            optimized_metrics["total_distance_km"]
        ]
    })

    st.bar_chart(
        distance_chart.set_index("Algorithm")
    )

    st.subheader("Optimized Routes")

    route_tabs = st.tabs(
        [f"Vehicle {i+1}" for i in range(len(optimized_result["routes"]))]
    )

    customer_ids = st.session_state["cleaned_df"]["customer_id"].tolist()

    for i, route in enumerate(optimized_result["routes"]):

        with route_tabs[i]:

            route_names = []

            for node in route:
                if node == 0:
                    route_names.append("Depot")
                else:
                    route_names.append(customer_ids[node - 1])

            st.write(" → ".join(route_names))

            route_demand = sum(
                demands[node - 1]
                for node in route[1:-1]
            )

            st.write(
                f"Vehicle load: {route_demand} / {vehicle_capacity}"
            )

    st.subheader("Route Map")

    route_map = create_route_map(
        locations,
        optimized_result["routes"]
    )

    st_folium(
        route_map,
        width=None,
        height=650,
        key="optimized_route_map"
    )

    st.subheader("Baseline Route Map")

    baseline_map = create_route_map(
        locations,
        baseline_result["routes"]
    )

    st_folium(
        baseline_map,
        width=None,
        height=650,
        key="baseline_route_map"
    )

    st.subheader("Download Results")

    export_data = []

    for vehicle_id, route in enumerate(optimized_result["routes"], 1):

        route_names = [
            "Depot" if node == 0 else customer_ids[node - 1]
            for node in route
        ]

        route_demand = sum(
            demands[node - 1]
            for node in route[1:-1]
        )

        export_data.append({
            "vehicle": vehicle_id,
            "route": " -> ".join(route_names),
            "load": route_demand,
            "capacity": vehicle_capacity
        })

    export_df = pd.DataFrame(export_data)

    st.download_button(
        "Download optimized routes CSV",
        data=export_df.to_csv(index=False),
        file_name="optimized_routes.csv",
        mime="text/csv"
    )

    st.download_button(
        "Download comparison CSV",
        data=comparison_df.to_csv(index=False),
        file_name="algorithm_comparison.csv",
        mime="text/csv"
    )

else:

    st.markdown(
        """
        ### How to use

        1. Upload a CSV or use the sample dataset.
        2. Configure your fleet.
        3. Set depot coordinates.
        4. Click **Optimize Routes**.
        5. Explore routes, maps, metrics and sustainability estimates.
        """
    )
