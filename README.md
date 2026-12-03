# AtlasIQ – Flood & Supply Chain Risk Intelligence

**AtlasIQ** is a data-driven risk intelligence platform that analyzes potential flood-related risks and supply chain exposure for warehouse locations across India.

It combines data preprocessing, geospatial analysis, rule-based risk scoring, flood exposure estimation, interactive data visualization, user authentication, and REST API development.

> **Project Note:** AtlasIQ is a portfolio demonstration project. Its datasets and risk scores are illustrative and must not be interpreted as verified real-world flood forecasts or emergency warnings.

## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Running the Project](#running-the-project)
- [API Endpoints](#api-endpoints)
- [Authentication and Security](#authentication-and-security)
- [Risk Calculation Method](#risk-calculation-method)
- [Flood Exposure Analysis](#flood-exposure-analysis)
- [Dataset Information](#dataset-information)
- [Testing](#testing)
- [Limitations](#limitations)
- [Future Enhancements](#future-enhancements)
- [Author](#author)

## Project Overview

AtlasIQ evaluates warehouse locations against nearby disaster events to estimate potential warehouse risk and flood exposure.

The platform calculates geographical distances, considers event severity and proximity, and presents the resulting insights through an interactive Streamlit dashboard and FastAPI backend.

## Key Features

- **Data Cleaning:** Validates and preprocesses warehouse and disaster-event datasets.
- **Geospatial Analysis:** Calculates geographical distances using the Haversine formula.
- **Risk Scoring:** Estimates warehouse risk using event severity and geographical proximity.
- **Flood Exposure Analysis:** Estimates warehouse exposure to nearby flood-related events.
- **Interactive Dashboard:** Displays warehouse locations, KPIs, risk distribution, city-wise comparisons, and flood exposure insights.
- **REST API:** Provides endpoints for warehouse risk and flood exposure information.
- **Summary Analytics:** Provides risk and flood exposure summary statistics.
- **User Authentication:** Supports registration, login, and logout.
- **Email Verification:** Sends account verification links through Gmail OAuth.
- **Password Recovery:** Provides time-limited password-reset links.
- **Password Security:** Uses Argon2 password hashing and account lockout.
- **Automated Testing:** Uses Pytest to validate application functionality.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| FastAPI | REST API development |
| Pydantic | API data validation |
| Uvicorn | API server |
| SQLAlchemy | Database operations |
| SQLite | Local authentication database |
| Argon2 | Password hashing |
| Google Gmail API | Email delivery |
| Google OAuth | Gmail authorization |
| python-dotenv | Environment variable management |
| Pytest | Automated testing |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text
AtlasIQ/
├── api/
│   ├── __init__.py
│   └── main.py
├── dashboard/
│   ├── app.py
│   ├── auth_ui.py
│   └── assets/
├── data/
│   ├── warehouses.csv
│   ├── disaster_events.csv
│   └── warehouse_risk_results.csv
├── documentation/
├── notebooks/
├── screenshots/
├── src/
│   ├── auth/
│   ├── data_pipeline/
│   ├── geospatial/
│   ├── prediction/
│   └── risk_engine/
├── tests/
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Windows PowerShell (commands below use PowerShell syntax)

### 1. Clone the Repository

```powershell
git clone https://github.com/minakshi-cell/AtlasIQ.git
```

### 2. Navigate to the Project Folder

```powershell
cd AtlasIQ
```

### 3. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a local `.env` file:

```powershell
Copy-Item .env.example .env
```

Set the application URL in `.env`:

```env
APP_BASE_URL=http://localhost:8501
```

Configure any additional environment variables required by the application.

### 7. Configure Gmail OAuth (Optional Email Features)

To use email verification and password-reset functionality on a new computer:

1. Set up your own Google Cloud OAuth Desktop application credentials.
2. Place the downloaded client credentials file at `.secrets/client_secret.json`.
3. Run the authorization setup:

```powershell
python -m src.auth.google_oauth_setup
```

4. Complete Google authorization in the browser. The process generates `.secrets/token.json`.

The Gmail integration uses the `gmail.send` permission to send verification and password-reset emails.

**Security:** Never upload `.secrets/client_secret.json`, `.secrets/token.json`, or your local `.env` file to GitHub.

### 8. Initialize the Authentication Database

For a fresh installation:

```powershell
python -m src.auth.init_db
```

This creates the local SQLite authentication database and its required tables.

The database is generated locally and is not included in the repository.

## Running the Project

### 1. Generate Warehouse Risk Results

```powershell
python -m src.risk_engine.risk_calculator
```

The calculated results are saved to:

```text
data/warehouse_risk_results.csv
```

### 2. Launch the Streamlit Dashboard

```powershell
python -m streamlit run dashboard/app.py
```

Open the dashboard:

http://localhost:8501

### 3. Run the FastAPI Backend

```powershell
python -m uvicorn api.main:app --reload
```

API base URL:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

### 4. Run Automated Tests

```powershell
python -m pytest -v
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | API health check |
| GET | `/warehouses/risks` | Retrieve warehouse risk details with optional filters |
| GET | `/warehouses/risks/summary` | Warehouse risk summary statistics |
| GET | `/warehouses/flood-exposure` | Flood exposure details for all warehouses |
| GET | `/warehouses/flood-exposure/summary` | Flood exposure summary statistics |
| GET | `/warehouses/{warehouse_name}` | Risk details for a specific warehouse |
| GET | `/warehouses/{warehouse_name}/flood-exposure` | Flood exposure details for a specific warehouse |

The warehouse risk endpoint supports optional city-wise and risk-level filtering.

## Authentication and Security

AtlasIQ includes a dashboard authentication system with:

- User registration, login, and logout.
- Email verification before account access.
- Argon2 password hashing.
- Password length policy of 12–128 characters.
- Account lockout after 5 unsuccessful login attempts for 15 minutes.
- One-time email verification links that expire after 15 minutes.
- One-time password-reset links that expire after 15 minutes.
- Hashed verification and password-reset tokens stored in the database.

### Security Notes

- Authentication data is stored locally using SQLite.
- Gmail emails are sent through Google OAuth using the `gmail.send` scope.
- OAuth credentials, tokens, and local environment files must never be uploaded to GitHub.
- FastAPI endpoints currently provide read-only data access and are not protected by dashboard login.
- Production deployment would require HTTPS, secure server-side sessions, CSRF protection, rate limiting, email throttling, and production-grade secrets management.

AtlasIQ is a portfolio demonstration project, not a production-certified security platform.

## Risk Calculation Method

AtlasIQ uses an illustrative rule-based risk scoring approach.

### Severity Weights

| Event Severity | Weight |
|---|---:|
| High | 100 |
| Medium | 65 |
| Low | 30 |

### Risk Score Formula

```text
Risk Score = Severity Score × Proximity Factor

Proximity Factor = max(0, 1 - Distance / 200)
```

Where:

- Distance is the geographical distance to the nearest disaster event in kilometers.
- 200 km is an illustrative proximity threshold.

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 70 or above | High |
| 35 to below 70 | Medium |
| Below 35 | Low |

## Flood Exposure Analysis

The flood exposure component evaluates warehouse proximity to flood-related disaster events.

It provides:

- Flood exposure scores for warehouse locations.
- Nearest flood event information.
- Event severity and date details.
- Distance to the nearest flood event.
- High, Medium, and Low exposure classifications.
- Individual warehouse flood exposure details through the API.

The exposure score is an illustrative estimate, not a validated flood forecasting model.

## Dataset Information

AtlasIQ currently uses illustrative demonstration datasets:

| Dataset | Description |
|---|---|
| `warehouses.csv` | 12 warehouse records with names, locations, coordinates, and sample asset values |
| `disaster_events.csv` | 6 sample disaster-event records with locations, severity levels, and dates |
| `warehouse_risk_results.csv` | Calculated risk scores and classifications for 12 warehouses |

**Important:** Warehouse records, asset values, and disaster events are fictional demonstration data. They do not represent verified real-world disaster records or actual warehouse information.

## Testing

AtlasIQ uses Pytest for automated testing.

Test coverage includes:

- API home and health endpoints.
- Warehouse risk retrieval and individual warehouse details.
- City-wise and risk-level filtering.
- API input validation and error handling.
- Risk and flood exposure summary statistics.
- Flood exposure API endpoints.
- Data cleaning and duplicate record handling.
- Disaster event date conversion.
- Geographical distance calculation and distance symmetry.
- Risk score calculation and classification.
- Flood exposure estimation and output validation.
- User registration and login security.
- Password hashing and account lockout.
- Email verification workflows.
- Password reset and token expiry.

Run the complete test suite:

```powershell
python -m pytest -v
```

**Latest Test Results:** 70 tests passed successfully (December 2, 2026).

## Limitations

- The current risk scoring approach is rule-based and illustrative.
- The 200 km proximity threshold is a demonstration assumption, not a validated flood-impact boundary.
- The datasets contain fictional demonstration records.
- Risk and exposure scores should not be interpreted as actual flood forecasts or emergency warnings.
- Real-world deployment would require verified historical disaster data, hydrological information, and model validation.

## Future Enhancements

- Integrate real-time weather and flood-related data APIs.
- Improve risk scoring using verified historical disaster datasets.
- Explore machine learning models for flood risk prediction.
- Add advanced geographical analysis and location-based insights.
- Implement automated alerts for high-risk warehouses.
- Extend API functionality with additional search capabilities.

## Project Status

AtlasIQ is a portfolio demonstration project combining data analytics, geospatial risk estimation, dashboard development, authentication, email integration, and API development.

**Completed components:**

- Data cleaning and preprocessing.
- Geospatial distance analysis using the Haversine formula.
- Rule-based warehouse risk calculation.
- Flood exposure estimation.
- Interactive Streamlit dashboard.
- User registration, login, and logout.
- Argon2 password hashing and account lockout.
- Gmail OAuth integration and email verification.
- Forgot-password and password-reset functionality.
- FastAPI REST API with 8 endpoints.
- Risk and flood exposure summary analytics.
- Automated testing: 70 tests passed.
- Python compilation verification.

## Author

**Developed by:** Minakshi Chaurasia

**Project:** AtlasIQ – Flood & Supply Chain Risk Intelligence

**Purpose:** Data Analytics and Python Portfolio Project

**GitHub:** https://github.com/minakshi-cell/AtlasIQ

## Copyright Notice

Copyright © 2026 Minakshi Chaurasia. All Rights Reserved.

AtlasIQ's original source code, documentation, and project materials are the intellectual work of the author. No permission is granted to reproduce, redistribute, or commercially use this work without prior written permission from the copyright owner.
