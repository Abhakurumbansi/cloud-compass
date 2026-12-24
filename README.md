# Cloud Compass

Cloud Compass is a cloud decision support system that helps users
choose between AWS, Azure, and GCP based on budget, project type,
experience level, and region.

## Features
- Weighted scoring decision engine
- Explainable recommendations
- Dynamic cost estimation
- Visual cost comparison
- Risk assessment

## Tech Stack
- FastAPI
- Python
- HTML, CSS, JavaScript

## How Kiro Helped
Kiro helped accelerate development by guiding the design of the
decision engine, improving explainability, and speeding up iteration.

## Run locally

From the repository root on macOS or Linux with Python 3.10 or newer, run

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open [Cloud Compass](http://127.0.0.1:8000/) and select a budget, project type, experience level and region. Choose **Get Recommendation** to compare provider scores and review the reasoning. The form needs the running API.

## Check the API

Open [the interactive API documentation](http://127.0.0.1:8000/docs) and try `POST /evaluate` with this example.

```json
{"budget":"low","project_type":"student","experience":"beginner","region":"india"}
```

The response should include a recommended provider, a comparison of AWS, Azure and GCP, and a decision trace. Scores use rules and illustrative costs. Check current provider pricing before planning a deployment.
