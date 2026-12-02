import pytest

from src.risk_engine.risk_calculator import (
    calculate_distance,
    calculate_risk
)


def test_same_location_distance_is_zero():
    distance = calculate_distance(26.4499, 80.3319, 26.4499, 80.3319)
    assert distance == 0


def test_distance_is_positive():
    distance = calculate_distance(26.4499, 80.3319, 25.5941, 85.1376)
    assert distance > 0


def test_distance_is_symmetric():
    distance1 = calculate_distance(26.4499, 80.3319, 25.5941, 85.1376)
    distance2 = calculate_distance(25.5941, 85.1376, 26.4499, 80.3319)
    assert distance1 == pytest.approx(distance2)


def test_risk_results_are_valid():
    results = calculate_risk()

    # Verify all 12 warehouses are included
    assert len(results) == 12

    # Verify risk scores are within valid range
    assert results["risk_score"].between(0, 100).all()

    # Verify risk levels are valid
    assert set(results["risk_level"].unique()).issubset(
        {"High", "Medium", "Low"}
    )

    # Verify important columns are present
    assert "warehouse_name" in results.columns
    assert "nearest_event" in results.columns
    assert "distance_km" in results.columns