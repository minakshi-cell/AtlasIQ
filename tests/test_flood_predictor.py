from src.prediction.flood_predictor import estimate_flood_exposure


def test_flood_exposure_returns_all_warehouses():
    results = estimate_flood_exposure()

    assert len(results) == 12


def test_flood_exposure_scores_are_valid():
    results = estimate_flood_exposure()

    assert results["exposure_score"].between(0, 100).all()


def test_flood_exposure_levels_are_valid():
    results = estimate_flood_exposure()

    assert set(results["exposure_level"].unique()).issubset(
        {"High", "Medium", "Low"}
    )


def test_flood_exposure_contains_required_columns():
    results = estimate_flood_exposure()

    required_columns = [
        "warehouse_name",
        "city",
        "nearest_flood_event_city",
        "event_severity",
        "event_date",
        "distance_km",
        "exposure_score",
        "exposure_level"
    ]

    assert all(
        column in results.columns
        for column in required_columns
    )
