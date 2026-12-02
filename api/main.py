from datetime import datetime

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from src.risk_engine.risk_calculator import calculate_risk
from src.prediction.flood_predictor import estimate_flood_exposure

class WarehouseRiskResponse(BaseModel):
    warehouse_name: str
    city: str
    nearest_event: str
    nearest_event_city: str
    event_severity: str
    event_date: datetime
    distance_km: float
    risk_score: float
    risk_level: str


app = FastAPI(
    title="AtlasIQ API",
    description="Flood and Supply Chain Risk Intelligence API",
    version="1.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AtlasIQ API",
        "status": "Online",
        "project": "Flood & Supply Chain Risk Intelligence"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get(
    "/warehouses/risks",
    response_model=list[WarehouseRiskResponse],
    summary="Get Warehouse Risk Analysis",
    description="Retrieve risk analysis for all warehouses. Optionally filter results by city, risk level, or both. City matching is case-insensitive. Risk levels: High, Medium, Low.",
    response_description="List of warehouse risk analysis records.",
    responses={
        200: {
            "description": "Warehouse risk records retrieved successfully.",
            "content": {
                "application/json": {
                    "example": [
                        {
                            "warehouse_name": "Kanpur Central",
                            "city": "Kanpur",
                            "nearest_event": "Flood",
                            "nearest_event_city": "Kanpur",
                            "event_severity": "High",
                            "event_date": "2026-07-15T00:00:00",
                            "distance_km": 1.38,
                            "risk_score": 99.31,
                            "risk_level": "High"
                        }
                    ]
                }
            }
        }
    }
)
def get_warehouse_risks(
    city: str | None = Query(default=None, min_length=1, description="Filter warehouses by city name", examples=["Kanpur"]),
    risk_level: str | None = Query(default=None, min_length=1, description="Filter warehouses by risk level: High, Medium, or Low", examples=["High"])
):
    risk_data = calculate_risk()

    if risk_level:
        valid_levels = ["High", "Medium", "Low"]

        if risk_level.capitalize() not in valid_levels:
            raise HTTPException(
                status_code=400,
                detail="Invalid risk level. Use High, Medium, or Low."
            )

        risk_data = risk_data[
            risk_data["risk_level"].str.lower()
            == risk_level.lower()
        ]

    if city:
        risk_data = risk_data[
            risk_data["city"].str.lower()
            == city.strip().lower()
        ]

    return risk_data.to_dict(orient="records")

@app.get(
    "/warehouses/risks/summary",
    summary="Get Warehouse Risk Summary",
    description="Retrieve overall warehouse risk statistics across all warehouses."
)
def get_warehouse_risk_summary():
    risk_data = calculate_risk()

    return {
        "total_warehouses": int(len(risk_data)),
        "high_risk": int((risk_data["risk_level"] == "High").sum()),
        "medium_risk": int((risk_data["risk_level"] == "Medium").sum()),
        "low_risk": int((risk_data["risk_level"] == "Low").sum()),
        "average_risk_score": round(float(risk_data["risk_score"].mean()), 2)
    }


@app.get(
    "/warehouses/flood-exposure",
    summary="Get Warehouse Flood Exposure",
    description="Retrieve illustrative flood exposure analysis for all warehouses."
)
def get_flood_exposure(
    exposure_level: str | None = Query(
        default=None,
        description="Filter by flood exposure level: High, Medium, or Low"
    ),
    city: str | None = Query(
        default=None,
        min_length=1,
        description="Filter flood exposure by city name"
    )
):
    exposure_data = estimate_flood_exposure()

    if exposure_level is not None:
        valid_levels = ["high", "medium", "low"]
        selected_level = exposure_level.strip().lower()

        if selected_level not in valid_levels:
            raise HTTPException(
                status_code=400,
                detail="Invalid exposure level. Use High, Medium, or Low."
            )

        exposure_data = exposure_data[
            exposure_data["exposure_level"].str.strip().str.lower()
            == selected_level
        ]

    if city is not None:
        exposure_data = exposure_data[
            exposure_data["city"].str.strip().str.lower()
            == city.strip().lower()
        ]

    return exposure_data.to_dict(orient="records")


@app.get(
    "/warehouses/flood-exposure/summary",
    summary="Get Flood Exposure Summary",
    description="Retrieve overall flood exposure statistics across all warehouses."
)
def get_flood_exposure_summary():
    exposure_data = estimate_flood_exposure()

    return {
        "total_warehouses": int(len(exposure_data)),
        "high_exposure": int((exposure_data["exposure_level"] == "High").sum()),
        "medium_exposure": int((exposure_data["exposure_level"] == "Medium").sum()),
        "low_exposure": int((exposure_data["exposure_level"] == "Low").sum()),
        "average_exposure_score": round(float(exposure_data["exposure_score"].mean()), 2)
    }

@app.get(
    "/warehouses/{warehouse_name}",
    response_model=WarehouseRiskResponse,
    summary="Get Individual Warehouse Risk",
    description="Retrieve detailed risk analysis for a specific warehouse using its warehouse name. Warehouse name matching is case-insensitive.",
    response_description="Detailed risk analysis record for the requested warehouse.",
    responses={
        200: {
            "description": "Warehouse risk details retrieved successfully.",
            "content": {
                "application/json": {
                    "example": {
                        "warehouse_name": "Kanpur Central",
                        "city": "Kanpur",
                        "nearest_event": "Flood",
                        "nearest_event_city": "Kanpur",
                        "event_severity": "High",
                        "event_date": "2026-07-15T00:00:00",
                        "distance_km": 1.38,
                        "risk_score": 99.31,
                        "risk_level": "High"
                    }
                }
            }
        },
        404: {
            "description": "Warehouse not found."
        }
    }
)
def get_warehouse_risk(warehouse_name: str):
    risk_data = calculate_risk()

    warehouse = risk_data[
        risk_data["warehouse_name"].str.lower()
        == warehouse_name.lower()
    ]

    if warehouse.empty:
        raise HTTPException(
            status_code=404,
            detail="Warehouse not found"
        )

    return warehouse.to_dict(orient="records")[0]














@app.get(
    "/warehouses/{warehouse_name}/flood-exposure",
    summary="Get Individual Warehouse Flood Exposure",
    description="Retrieve flood exposure analysis for a specific warehouse."
)
def get_warehouse_flood_exposure(warehouse_name: str):
    exposure_data = estimate_flood_exposure()

    warehouse = exposure_data[
        exposure_data["warehouse_name"].str.strip().str.lower()
        == warehouse_name.strip().lower()
    ]

    if warehouse.empty:
        raise HTTPException(
            status_code=404,
            detail="Warehouse flood exposure not found"
        )

    return warehouse.to_dict(orient="records")[0]
