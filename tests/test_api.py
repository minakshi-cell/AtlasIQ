from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "Online"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_all_warehouse_risks_endpoint():
    response = client.get("/warehouses/risks")

    assert response.status_code == 200
    assert len(response.json()) == 12


def test_individual_warehouse_endpoint():
    response = client.get("/warehouses/Kanpur Central")

    assert response.status_code == 200
    assert response.json()["warehouse_name"] == "Kanpur Central"


def test_unknown_warehouse_returns_404():
    response = client.get("/warehouses/UnknownWarehouse")

    assert response.status_code == 404
    assert response.json()["detail"] == "Warehouse not found"
def test_city_filter():
    response = client.get("/warehouses/risks?city=Kanpur")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["city"] == "Kanpur"


def test_risk_level_filter():
    response = client.get("/warehouses/risks?risk_level=High")

    assert response.status_code == 200
    assert len(response.json()) == 4
    assert all(
        warehouse["risk_level"] == "High"
        for warehouse in response.json()
    )


def test_invalid_risk_level_returns_400():
    response = client.get("/warehouses/risks?risk_level=Extreme")

    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Invalid risk level. Use High, Medium, or Low."
    )


def test_combined_city_and_risk_level_filter():
    response = client.get(
        "/warehouses/risks?city=Kanpur&risk_level=High"
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["city"] == "Kanpur"
    assert response.json()[0]["risk_level"] == "High"


def test_empty_city_returns_422():
    response = client.get("/warehouses/risks?city=")

    assert response.status_code == 422


def test_empty_risk_level_returns_422():
    response = client.get("/warehouses/risks?risk_level=")

    assert response.status_code == 422


def test_flood_exposure_returns_all_warehouses():
    response = client.get("/warehouses/flood-exposure")

    assert response.status_code == 200
    assert len(response.json()) == 12
    assert "exposure_score" in response.json()[0]
    assert "exposure_level" in response.json()[0]


def test_individual_warehouse_flood_exposure():
    response = client.get(
        "/warehouses/Kanpur Central/flood-exposure"
    )

    assert response.status_code == 200
    assert response.json()["warehouse_name"] == "Kanpur Central"
    assert "exposure_score" in response.json()
    assert "exposure_level" in response.json()


def test_unknown_warehouse_flood_exposure_returns_404():
    response = client.get(
        "/warehouses/Unknown Warehouse/flood-exposure"
    )

    assert response.status_code == 404


def test_flood_exposure_high_filter():
    response = client.get("/warehouses/flood-exposure?exposure_level=High")

    assert response.status_code == 200
    assert len(response.json()) > 0
    assert all(item["exposure_level"] == "High" for item in response.json())


def test_flood_exposure_medium_filter():
    response = client.get("/warehouses/flood-exposure?exposure_level=Medium")

    assert response.status_code == 200
    assert len(response.json()) > 0
    assert all(item["exposure_level"] == "Medium" for item in response.json())


def test_flood_exposure_low_filter():
    response = client.get("/warehouses/flood-exposure?exposure_level=Low")

    assert response.status_code == 200
    assert len(response.json()) > 0
    assert all(item["exposure_level"] == "Low" for item in response.json())


def test_invalid_flood_exposure_level_returns_400():
    response = client.get("/warehouses/flood-exposure?exposure_level=Critical")

    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid exposure level. Use High, Medium, or Low."


def test_flood_exposure_city_filter():
    response = client.get("/warehouses/flood-exposure?city=Kanpur")

    assert response.status_code == 200
    assert len(response.json()) > 0
    assert all(item["city"] == "Kanpur" for item in response.json())


def test_flood_exposure_city_filter_is_case_insensitive():
    response = client.get("/warehouses/flood-exposure?city=kanpur")

    assert response.status_code == 200
    assert len(response.json()) > 0
    assert all(item["city"].lower() == "kanpur" for item in response.json())


def test_empty_flood_exposure_city_returns_422():
    response = client.get("/warehouses/flood-exposure?city=")

    assert response.status_code == 422


def test_flood_exposure_summary_returns_correct_counts():
    response = client.get("/warehouses/flood-exposure/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_warehouses"] == 12
    assert data["high_exposure"] == 4
    assert data["medium_exposure"] == 3
    assert data["low_exposure"] == 5


def test_flood_exposure_summary_average_score_is_valid():
    response = client.get("/warehouses/flood-exposure/summary")

    assert response.status_code == 200

    average_score = response.json()["average_exposure_score"]

    assert isinstance(average_score, (int, float))
    assert 0 <= average_score <= 100


def test_warehouse_risk_summary_returns_correct_counts():
    response = client.get("/warehouses/risks/summary")

    assert response.status_code == 200

    data = response.json()

    assert data["total_warehouses"] == 12
    assert data["high_risk"] + data["medium_risk"] + data["low_risk"] == 12


def test_warehouse_risk_summary_average_score_is_valid():
    response = client.get("/warehouses/risks/summary")

    assert response.status_code == 200

    average_score = response.json()["average_risk_score"]

    assert isinstance(average_score, (int, float))
    assert 0 <= average_score <= 100
