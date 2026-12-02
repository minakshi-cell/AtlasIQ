import pandas as pd
from pathlib import Path

def clean_warehouse_data(data):
    """Clean and validate warehouse data."""

    required_columns = [
        "warehouse_id",
        "warehouse_name",
        "city",
        "state",
        "latitude",
        "longitude",
        "asset_value_inr"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    data = data.copy()

    # Remove duplicate warehouse records
    data = data.drop_duplicates(
        subset=["warehouse_id"]
    )

    # Convert numeric columns
    numeric_columns = [
        "latitude",
        "longitude",
        "asset_value_inr"
    ]

    for col in numeric_columns:
        data[col] = pd.to_numeric(
            data[col],
            errors="coerce"
        )

    # Remove records with missing required values
    data = data.dropna(
        subset=required_columns
    )

    # Validate geographical coordinates
    invalid_coordinates = (
        ~data["latitude"].between(-90, 90)
        | ~data["longitude"].between(-180, 180)
    )

    if invalid_coordinates.any():
        raise ValueError("Invalid geographical coordinates found.")

    # Asset value cannot be negative
    if (data["asset_value_inr"] < 0).any():
        raise ValueError("Negative asset values found.")

    return data.reset_index(drop=True)

def load_warehouse_data():
    """Load warehouse data from the project CSV file."""

    project_root = Path(__file__).resolve().parents[2]

    file_path = project_root / "data" / "warehouses.csv"

    warehouses = pd.read_csv(file_path)

    return warehouses

def clean_disaster_data(data):
    """Clean and validate disaster event data."""

    required_columns = [
        "event_id",
        "event_type",
        "city",
        "state",
        "latitude",
        "longitude",
        "severity",
        "event_date"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing disaster columns: {missing_columns}"
        )

    data = data.copy()

    # Remove duplicate event IDs
    data = data.drop_duplicates(
        subset=["event_id"]
    )

    # Convert coordinates to numeric
    for col in ["latitude", "longitude"]:
        data[col] = pd.to_numeric(
            data[col],
            errors="coerce"
        )

    # Convert event dates
    data["event_date"] = pd.to_datetime(
        data["event_date"],
        errors="coerce"
    )

    # Remove missing required values
    data = data.dropna(
        subset=required_columns
    )

    # Validate coordinates
    invalid_coordinates = (
        ~data["latitude"].between(-90, 90)
        | ~data["longitude"].between(-180, 180)
    )

    if invalid_coordinates.any():
        raise ValueError("Invalid disaster coordinates found.")

    # Validate severity
    valid_severities = ["High", "Medium", "Low"]

    if not data["severity"].isin(valid_severities).all():
        raise ValueError("Invalid disaster severity found.")

    return data.reset_index(drop=True)

def load_disaster_data():
    """Load disaster event data from the project CSV file."""

    project_root = Path(__file__).resolve().parents[2]
    file_path = project_root / "data" / "disaster_events.csv"

    disasters = pd.read_csv(file_path)

    return disasters

if __name__ == "__main__":

    # WAREHOUSE DATA
    warehouses = clean_warehouse_data(
        load_warehouse_data()
    )

    print("\nATLASIQ - WAREHOUSE DATA")
    print("=" * 50)
    print("Records after cleaning:", len(warehouses))
    print(warehouses.head())

    print("\nWarehouse Missing Values:")
    print(warehouses.isnull().sum())

    # DISASTER DATA
    disasters = clean_disaster_data(
        load_disaster_data()
    )

    print("\nATLASIQ - DISASTER EVENTS DATA")
    print("=" * 50)
    print("Records after cleaning:", len(disasters))
    print(disasters.head())

    print("\nDisaster Missing Values:")
    print(disasters.isnull().sum())

    print("\nDisaster Duplicate Rows:")
    print(disasters.duplicated().sum())

    print("\nDisaster Column Data Types:")
    print(disasters.dtypes)