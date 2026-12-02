import pandas as pd
from pathlib import Path

from src.data_pipeline.data_processor import (
    clean_warehouse_data,
    clean_disaster_data
)
from src.geospatial.geo_analyzer import calculate_distance


def calculate_risk():
    project_root = Path(__file__).resolve().parents[2]

    warehouse_data = pd.read_csv(
        project_root / "data" / "warehouses.csv"
    )

    event_data = pd.read_csv(
        project_root / "data" / "disaster_events.csv"
    )

    warehouses = clean_warehouse_data(warehouse_data)
    events = clean_disaster_data(event_data)

    if warehouses.empty:
        raise ValueError("Warehouse dataset is empty.")

    if events.empty:
        raise ValueError("Disaster events dataset is empty.")

    # Illustrative risk model using severity and geographical proximity.
    # The 200 km threshold is a demo assumption, not a validated flood boundary.

    severity_weights = {
        "High": 100,
        "Medium": 65,
        "Low": 30
    }

    results = []

    for _, warehouse in warehouses.iterrows():
        nearest_event = None
        nearest_distance = float("inf")

        for _, event in events.iterrows():
            distance = calculate_distance(
                warehouse["latitude"],
                warehouse["longitude"],
                event["latitude"],
                event["longitude"]
            )

            if distance < nearest_distance:
                nearest_distance = distance
                nearest_event = event

        severity_score = severity_weights.get(
            nearest_event["severity"], 30
        )

        proximity_factor = max(0, 1 - nearest_distance / 200)

        risk_score = round(severity_score * proximity_factor, 2)

        if risk_score >= 70:
            risk_level = "High"
        elif risk_score >= 35:
            risk_level = "Medium"
        else:
            risk_level = "Low"

        results.append({
            "warehouse_name": warehouse["warehouse_name"],
            "city": warehouse["city"],
            "nearest_event": nearest_event["event_type"],
            "nearest_event_city": nearest_event["city"],
            "event_severity": nearest_event["severity"],
            "event_date": nearest_event["event_date"],
            "distance_km": round(nearest_distance, 2),
            "risk_score": risk_score,
            "risk_level": risk_level
        })

    return pd.DataFrame(results)


if __name__ == "__main__":
    risk_results = calculate_risk()

    print("\nATLASIQ - WAREHOUSE RISK ANALYSIS")
    print("=" * 65)
    print(risk_results.to_string(index=False))

    output_path = (
        Path(__file__).resolve().parents[2]
        / "data"
        / "warehouse_risk_results.csv"
    )

    risk_results.to_csv(output_path, index=False)
    print(f"\nRisk results saved to: {output_path}")
