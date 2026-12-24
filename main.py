from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel

from decision_engine import evaluate_cloud

app = FastAPI(
    title="CloudCompass",
    description="Cloud decision support system",
    version="2.1.0"
)

# -----------------------------
# Request Model
# -----------------------------
class CloudEvaluationRequest(BaseModel):
    budget: str
    project_type: str
    experience: str
    region: str

# -----------------------------
# Frontend
# -----------------------------
ROOT = Path(__file__).resolve().parent


@app.get('/static/style.css')
def stylesheet():
    return FileResponse(ROOT / 'style.css', media_type='text/css')


@app.get('/static/script.js')
def javascript():
    return FileResponse(ROOT / 'script.js', media_type='application/javascript')


@app.get("/")
def index():
    return FileResponse(ROOT / 'index.html')

# -----------------------------
# API (FINAL – PHASE 1 + 2 + 3)
# -----------------------------
@app.post("/evaluate")
def evaluate(request: CloudEvaluationRequest):
    try:
        # Core decision engine
        result = evaluate_cloud(
            budget=request.budget,
            project_type=request.project_type,
            experience=request.experience,
            region=request.region
        )

        # Trade-offs (static, exam-friendly explanation)
        trade_offs = {
            "AWS": {
                "pros": ["Easy learning", "Huge ecosystem", "Free tier"],
                "cons": ["Pricing can be complex"]
            },
            "Azure": {
                "pros": ["Enterprise ready", "Microsoft integration"],
                "cons": ["Higher base cost"]
            },
            "GCP": {
                "pros": ["Best AI & data tools", "Simple pricing"],
                "cons": ["Smaller community"]
            }
        }

        # Why not others (decision clarity)
        why_not = {
            "AWS": "Pricing complexity at large scale",
            "Azure": "Enterprise-heavy for small or student projects",
            "GCP": "Smaller beginner ecosystem"
        }

        # Estimated monthly cost (India focused)
        cost_estimate = {
            "AWS": "₹0 – ₹1500 / month",
            "Azure": "₹2000 – ₹4000 / month",
            "GCP": "₹1500 – ₹3000 / month"
        }

        # Scoring logic explanation (matches decision_engine weights)
        scoring_logic = {
            "Budget suitability": "40%",
            "Experience level": "30%",
            "Project type": "20%",
            "Region compatibility": "10%"
        }

        # Persona explanation
        persona_explanation = (
            f"As a {request.experience} {request.project_type} user in {request.region}, "
            "you benefit most from cloud platforms that offer low-cost entry, "
            "beginner-friendly documentation, and regional availability."
        )

        return {
            # Final decision
            "recommended_cloud": result["recommended"],
            "user_persona": result["persona"],
            "persona_explanation": persona_explanation,

            # Confidence & explainability
            "confidence_score": result["confidence_score"],
            "scoring_logic": scoring_logic,
            "decision_trace": result["decision_trace"],

            # Detailed comparison (WITH SCORE BREAKDOWN)
            "comparison": result["comparison"],

            # Category insights
            "category_recommendations": result["category_recommendations"],

            # Supporting explanations
            "trade_offs": trade_offs,
            "why_not": why_not,
            "cost_estimate": cost_estimate
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
