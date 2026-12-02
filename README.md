# AtlasIQ – Flood & Supply Chain Risk Intelligence

AtlasIQ is a data-driven risk intelligence platform designed to analyze potential flood-related risks and supply chain exposure for warehouse locations across India.

The project combines data cleaning, geospatial analysis, rule-based risk scoring, flood exposure estimation, an interactive dashboard, and a REST API.

## Project Overview

AtlasIQ analyzes warehouse locations against nearby disaster events to calculate illustrative warehouse risk and flood exposure scores using event severity and geographical proximity.

## Key Features

- **Data Cleaning:** Validates and preprocesses warehouse and disaster event datasets.
- **Geospatial Analysis:** Calculates geographical distances using the Haversine formula.
- **Risk Scoring:** Calculates warehouse risk scores using event severity and proximity.
- **Flood Exposure Analysis:** Estimates warehouse exposure to nearby flood events.
- **Interactive Dashboard:** Displays warehouse risk maps, KPIs, risk distribution, city-wise comparisons, and flood exposure analysis.
- **REST API:** Provides FastAPI endpoints for warehouse risk and flood exposure information.
- **API Filtering:** Supports city-wise and risk-level filtering.
- **Summary Analytics:** Provides warehouse risk and flood exposure summary statistics.
- **User Authentication:** Supports account registration, login, and logout.
- **Email Verification:** Sends account verification links through Gmail OAuth.
- **Password Recovery:** Provides secure, time-limited password-reset links.
- **Password Security:** Uses Argon2 password hashing and account lockout.
- **Automated Testing:** Uses Pytest to validate project functionality.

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
| SQLAlchemy | Authentication database operations |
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
│
├── api/
│   ├── __init__.py
│   └── main.py
│
├── dashboard/
│   ├── app.py
│   ├── auth_ui.py
│   └── assets/
│       └── india_outline.svg
│
├── data/
│   ├── warehouses.csv
│   ├── disaster_events.csv
│   └── warehouse_risk_results.csv
│
├── documentation/
├── notebooks/
├── screenshots/
│
├── src/
│   ├── __init__.py
│   ├── auth/
│   │   ├── __init__.py
│   │   ├── controller.py
│   │   ├── dashboard_gate.py
│   │   ├── database.py
│   │   ├── email_service.py
│   │   ├── email_verification.py
│   │   ├── google_oauth_email.py
│   │   ├── google_oauth_setup.py
│   │   ├── init_db.py
│   │   ├── models.py
│   │   ├── password_reset.py
│   │   ├── security.py
│   │   └── service.py
│   ├── data_pipeline/
│   │   └── data_processor.py
│   ├── geospatial/
│   │   ├── __init__.py
│   │   └── geo_analyzer.py
│   ├── prediction/
│   │   ├── __init__.py
│   │   └── flood_predictor.py
│   └── risk_engine/
│       ├── __init__.py
│       └── risk_calculator.py
│
├── tests/
│   ├── test_api.py
│   ├── test_auth_security.py
│   ├── test_auth_service.py
│   ├── test_data_processor.py
│   ├── test_email_service.py
│   ├── test_email_verification.py
│   ├── test_flood_predictor.py
│   ├── test_password_reset.py
│   └── test_risk_calculator.py
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AtlasIQ.git
```

### 2. Navigate to the Project Folder

```bash
cd AtlasIQ
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create your local `.env` file from `.env.example`:

```powershell
Copy-Item .env.example .env
```

Set the application URL in `.env`:

```env
APP_BASE_URL=http://localhost:8501
```

### 7. Configure Gmail OAuth (New Computer)

For a new computer, use the existing Google Cloud OAuth Desktop application credentials.

1. Place the OAuth client credentials file at `.secrets/client_secret.json`.
2. Run the authorization command:

```powershell
python -m src.auth.google_oauth_setup
```

3. Complete Google authorization in the browser. The process creates `.secrets/token.json`.

The Gmail integration uses the gmail.send permission to send verification and password-reset emails.

**Important:** Never upload .secrets/client_secret.json or .secrets/token.json to GitHub.

Gmail authorization is already completed on the current development computer.

### 8. Initialize Authentication Database

For a fresh installation on a new computer, initialize the local authentication database:

```powershell
python -m src.auth.init_db
```

This creates the local SQLite authentication database and its required tables. The database is generated locally and is not included in the GitHub repository.

## How to Run the Project

### 1. Run the Risk Calculation Engine

```bash
python -m src.risk_engine.risk_calculator
```

This generates warehouse risk scores and saves the results to:

`data/warehouse_risk_results.csv`

### 2. Launch the Streamlit Dashboard

```bash
python -m streamlit run dashboard/app.py
```

Open the dashboard at:

`http://localhost:8501`

### 3. Run Automated Tests

```bash
python -m pytest -v
```

### 4. Run FastAPI Backend

```bash
python -m uvicorn api.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

API Documentation (Swagger UI):

`http://127.0.0.1:8000/docs`

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Check API health |
| GET | `/warehouses/risks` | Get warehouse risk details with optional city and risk-level filters |
| GET | `/warehouses/risks/summary` | Get warehouse risk summary statistics |
| GET | `/warehouses/flood-exposure` | Get flood exposure details for all warehouses |
| GET | `/warehouses/flood-exposure/summary` | Get flood exposure summary statistics |
| GET | `/warehouses/{warehouse_name}` | Get risk details for a specific warehouse |
| GET | `/warehouses/{warehouse_name}/flood-exposure` | Get flood exposure details for a specific warehouse |

## Authentication and Security

AtlasIQ includes a dashboard authentication system with the following features:

- User registration, login, and logout.
- Email verification before account access.
- Argon2 password hashing.
- Password length policy: 12 to 128 characters.
- Account lockout after 5 unsuccessful login attempts for 15 minutes.
- One-time email verification links that expire after 15 minutes.
- One-time password-reset links that expire after 15 minutes.
- Hashed verification and password-reset tokens stored in the database.

### Security Notes

- The authentication database is stored locally using SQLite.
- Gmail emails are sent through Google OAuth using the gmail.send scope.
- OAuth credentials, tokens, and local environment files must never be uploaded to GitHub.
- The FastAPI endpoints currently provide read-only data access and are not protected by dashboard login.
- Production deployment would require HTTPS, secure server-side sessions, CSRF protection, rate limiting, email throttling, and production-grade secrets management.

AtlasIQ is a portfolio demonstration project and is not a production-certified security platform.

## Risk Calculation Method

AtlasIQ uses an illustrative rule-based risk scoring approach.

### Severity Weights

| Event Severity | Weight |
|---|---:|
| High | 100 |
| Medium | 65 |
| Low | 30 |

### Risk Score Formula

Risk Score = Severity Score × Proximity Factor

Proximity Factor = max(0, 1 - Distance / 200)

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

AtlasIQ includes a flood exposure estimation component that evaluates warehouse proximity to flood-related disaster events.

The flood predictor provides:
- Flood exposure scores for warehouse locations.
- Nearest flood event information.
- Event severity and date details.
- Distance to the nearest flood event.
- High, Medium, and Low exposure classifications.
- Individual warehouse flood exposure details through the API.

The exposure score is an illustrative estimate based on the project's rule-based scoring approach. It is not a validated flood forecasting model.

## Dataset Information

AtlasIQ currently uses illustrative demonstration datasets:

- `warehouses.csv`: Contains 12 warehouse records with names, locations, coordinates, and sample asset values.
- `disaster_events.csv`: Contains 6 sample disaster event records with locations, severity levels, and dates.
- `warehouse_risk_results.csv`: Contains calculated risk scores and classifications for 12 warehouses.

**Note:** The warehouse records, asset values, and disaster events are fictional demonstration data. They do not represent verified real-world disaster records or actual warehouse information.

## Testing

AtlasIQ uses Pytest for automated testing.

The project includes automated tests covering:

- API home and health endpoints.
- Warehouse risk retrieval and individual warehouse details.
- Warehouse risk filtering by city and risk level.
- API input validation and error handling.
- Warehouse risk summary statistics.
- Flood exposure API endpoints and summary statistics.
- Individual warehouse flood exposure.
- Data cleaning and duplicate record handling.
- Disaster event date conversion.
- Geographical distance calculation and distance symmetry.
- Risk score calculation and classification.
- Flood exposure estimation and output validation.
- User registration and login security.
- Password hashing and account lockout.
- Email verification workflows.
- Password reset and token expiry.

### Run All Tests

```bash
python -m pytest -v
```

**Latest Test Results:** 70 tests passed successfully (December 2, 2026).

## Limitations

- The current risk scoring approach is rule-based and illustrative.
- The 200 km proximity threshold is a demo assumption, not a validated flood impact boundary.
- The datasets contain fictional demonstration records.
- Risk and exposure scores should not be interpreted as actual flood forecasts or emergency warnings.
- Real-world deployment would require verified historical disaster data, hydrological information, and model validation.

## Future Enhancements

- Integrate real-time weather and flood-related data APIs.
- Improve risk scoring using verified historical disaster datasets.
- Explore machine learning models for flood risk prediction.
- Add advanced geographical analysis and location-based insights.
- Implement automated risk alerts for high-risk warehouses.
- Improve API functionality with additional search capabilities.

## Project Status

AtlasIQ is a portfolio demonstration project combining data analytics, geospatial risk estimation, dashboard development, authentication, email integration, and API development.

### Completed Components

- Data cleaning and preprocessing.
- Geospatial distance analysis using the Haversine formula.
- Rule-based warehouse risk calculation.
- Flood exposure estimation.
- Interactive Streamlit dashboard.
- User registration, login, and logout.
- Argon2 password hashing and account lockout.
- Gmail OAuth integration and email verification.
- Forgot-password and password-reset functionality.
- FastAPI REST API backend with 8 endpoints.
- Risk and flood exposure summary analytics.
- Automated testing: 70 tests passed successfully.
- Python compilation check.

### Remaining Delivery Work

- Backup and duplicate-file cleanup.
- Capture complete project screenshots.
- Prepare and upload the GitHub repository.
- Prepare project presentation and interview explanations.
---

## Author

**Developed by:** Minakshi Chaurasia

**Project:** AtlasIQ – Flood & Supply Chain Risk Intelligence

**Purpose:** Data Analytics and Python Portfolio Project
