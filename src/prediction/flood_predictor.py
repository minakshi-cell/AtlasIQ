import pandas as pd
from pathlib import Path

from src.data_pipeline.data_processor import (
    clean_warehouse_data,
    clean_disaster_data
)
from src.geospatial.geo_analyzer import calculate_distance


def estimate_flood_exposure():
    """Estimate warehouse exposure using recorded flood events.

    This is an illustrative rule-based assessment,
    not a scientifically validated flood forecast.
    """

    project_root = Path(__file__).resolve().parents[2]

    warehouse_data = pd.read_csv(
        project_root / "data" / "warehouses.csv"
    )

    event_data = pd.read_csv(
        project_root / "data" / "disaster_events.csv"
    )

    warehouses = clean_warehouse_data(warehouse_data)
    events = clean_disaster_data(event_data)

    flood_events = events[
        events["event_type"].str.strip().str.lower() == "flood"
    ]

    if warehouses.empty:
        raise ValueError("Warehouse dataset is empty.")

    if flood_events.empty:
        raise ValueError("No flood events found in the dataset.")

    severity_weights = {
        "High": 100,
        "Medium": 65,
        "Low": 30
    }

    results = []

    for _, warehouse in warehouses.iterrows():

        distances = flood_events.apply(
            lambda event: calculate_distance(
                warehouse["latitude"],
                warehouse["longitude"],
                event["latitude"],
                event["longitude"]
            ),
            axis=1
        )

        nearest_index = distances.idxmin()
        nearest_event = flood_events.loc[nearest_index]
        nearest_distance = distances.loc[nearest_index]

        severity_score = severity_weights[nearest_event["severity"]]

        proximity_factor = max(
            0,
            1 - nearest_distance / 200
        )

        exposure_score = round(
            severity_score * proximity_factor,
            2
        )

        if exposure_score >= 70:
            exposure_level = "High"
        elif exposure_score >= 35:
            exposure_level = "Medium"
        else:
            exposure_level = "Low"

        results.append({
            "warehouse_name": warehouse["warehouse_name"],
            "city": warehouse["city"],
            "nearest_flood_event_city": nearest_event["city"],
            "event_severity": nearest_event["severity"],
            "event_date": nearest_event["event_date"],
            "distance_km": round(nearest_distance, 2),
            "exposure_score": exposure_score,
            "exposure_level": exposure_level
        })

    return pd.DataFrame(results)


if __name__ == "__main__":
    exposure_results = estimate_flood_exposure()

    print("\nATLASIQ - FLOOD EXPOSURE ANALYSIS")
    print("=" * 65)
    print(exposure_results.to_string(index=False))
