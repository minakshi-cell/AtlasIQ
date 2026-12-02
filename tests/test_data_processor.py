import pandas as pd

from src.data_pipeline.data_processor import (
    clean_warehouse_data,
    clean_disaster_data
)


def test_duplicate_warehouses_are_removed():
    data = pd.DataFrame([
        {
            "warehouse_id": "WH001",
            "warehouse_name": "Kanpur Central",
            "city": "Kanpur",
            "state": "Uttar Pradesh",
            "latitude": 26.4499,
            "longitude": 80.3319,
            "asset_value_inr": 5000000
        },
        {
            "warehouse_id": "WH001",
            "warehouse_name": "Kanpur Central",
            "city": "Kanpur",
            "state": "Uttar Pradesh",
            "latitude": 26.4499,
            "longitude": 80.3319,
            "asset_value_inr": 5000000
        }
    ])

    cleaned_data = clean_warehouse_data(data)

    assert len(cleaned_data) == 1
    assert cleaned_data.iloc[0]["warehouse_id"] == "WH001"


def test_duplicate_disaster_events_are_removed():
    data = pd.DataFrame([
        {
            "event_id": "EV001",
            "event_type": "Flood",
            "city": "Kanpur",
            "state": "Uttar Pradesh",
            "latitude": 26.4600,
            "longitude": 80.3400,
            "severity": "High",
            "event_date": "2026-07-15"
        },
        {
            "event_id": "EV001",
            "event_type": "Flood",
            "city": "Kanpur",
            "state": "Uttar Pradesh",
            "latitude": 26.4600,
            "longitude": 80.3400,
            "severity": "High",
            "event_date": "2026-07-15"
        }
    ])

    cleaned_data = clean_disaster_data(data)

    assert len(cleaned_data) == 1
    assert cleaned_data.iloc[0]["event_id"] == "EV001"


def test_disaster_event_date_is_converted():
    data = pd.DataFrame([
        {
            "event_id": "EV002",
            "event_type": "Flood",
            "city": "Patna",
            "state": "Bihar",
            "latitude": 25.6000,
            "longitude": 85.1500,
            "severity": "High",
            "event_date": "2026-07-20"
        }
    ])

    cleaned_data = clean_disaster_data(data)

    assert pd.api.types.is_datetime64_any_dtype(
        cleaned_data["event_date"]
    )