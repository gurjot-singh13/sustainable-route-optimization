
import pandas as pd


REQUIRED_COLUMNS = ["customer_id", "latitude", "longitude", "demand"]


def validate_delivery_data(df):
    """
    Validate delivery dataset and return a cleaned DataFrame.
    """

    errors = []

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing required columns: {missing_columns}"
        )
        return None, errors

    df = df[REQUIRED_COLUMNS].copy()

    if df.empty:
        errors.append("Delivery dataset is empty.")
        return None, errors

    if df["customer_id"].isnull().any():
        errors.append("Customer IDs cannot be missing.")

    if df["customer_id"].duplicated().any():
        errors.append("Duplicate customer IDs detected.")

    for column in ["latitude", "longitude", "demand"]:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    if df[["latitude", "longitude", "demand"]].isnull().any().any():
        errors.append(
            "Latitude, longitude and demand must contain valid numeric values."
        )

    if df["latitude"].dropna().apply(
        lambda x: not -90 <= x <= 90
    ).any():
        errors.append("Latitude must be between -90 and 90.")

    if df["longitude"].dropna().apply(
        lambda x: not -180 <= x <= 180
    ).any():
        errors.append("Longitude must be between -180 and 180.")

    if df["demand"].dropna().lt(0).any():
        errors.append("Demand cannot be negative.")

    if errors:
        return None, errors

    return df, []


def validate_vehicle_configuration(num_vehicles, vehicle_capacity, total_demand):
    """
    Validate vehicle count, capacity and aggregate fleet capacity.
    """

    errors = []

    if not isinstance(num_vehicles, int) or num_vehicles <= 0:
        errors.append("Number of vehicles must be a positive integer.")

    if vehicle_capacity <= 0:
        errors.append("Vehicle capacity must be greater than zero.")

    if total_demand < 0:
        errors.append("Total demand cannot be negative.")

    if (
        isinstance(num_vehicles, int)
        and num_vehicles > 0
        and vehicle_capacity > 0
        and total_demand > num_vehicles * vehicle_capacity
    ):
        errors.append(
            "Total demand exceeds the aggregate fleet capacity."
        )

    return errors
