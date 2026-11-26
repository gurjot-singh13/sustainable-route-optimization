
import pandas as pd

from src.distance import haversine_distance, create_distance_matrix
from src.data_processor import (
    validate_delivery_data,
    validate_vehicle_configuration
)


# Test 1: Distance between two points
distance = haversine_distance(
    28.6139, 77.2090,
    28.5355, 77.3910
)

print("Test 1 - Distance:", round(distance, 2), "km")


# Test 2: Distance matrix
locations = [
    (28.6139, 77.2090),
    (28.5355, 77.3910),
    (28.4595, 77.0266)
]

matrix = create_distance_matrix(locations)

print("\nTest 2 - Distance Matrix:")
print(matrix)

assert matrix.shape == (3, 3)
assert matrix[0][0] == 0
assert abs(matrix[0][1] - matrix[1][0]) < 1e-9


# Test 3: Valid dataset
df = pd.DataFrame({
    "customer_id": ["C1", "C2", "C3"],
    "latitude": [28.5355, 28.4595, 28.4089],
    "longitude": [77.3910, 77.0266, 77.3170],
    "demand": [2, 3, 4]
})

cleaned_df, errors = validate_delivery_data(df)

assert cleaned_df is not None
assert len(errors) == 0

print("\nTest 3 - Valid dataset passed")


# Test 4: Invalid negative demand
bad_df = df.copy()
bad_df.loc[0, "demand"] = -5

cleaned_df, errors = validate_delivery_data(bad_df)

assert cleaned_df is None
assert len(errors) > 0

print("Test 4 - Negative demand rejected")


# Test 5: Vehicle configuration
errors = validate_vehicle_configuration(
    num_vehicles=3,
    vehicle_capacity=10,
    total_demand=9
)

assert len(errors) == 0

print("Test 5 - Valid vehicle configuration passed")


# Test 6: Infeasible aggregate capacity
errors = validate_vehicle_configuration(
    num_vehicles=2,
    vehicle_capacity=5,
    total_demand=15
)

assert len(errors) > 0

print("Test 6 - Aggregate capacity violation detected")


print("\nAll Checkpoint 1 tests passed!")
