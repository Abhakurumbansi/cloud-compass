"""
CloudCompass Decision Engine

Professional cloud provider evaluation system for AWS, Azure, and GCP
with weighted criteria, explainability, and risk assessment.
"""

from typing import Dict, List, Any
from dataclasses import dataclass, field
from enum import Enum


# -------------------------------------------------
# Enums
# -------------------------------------------------
class RiskLevel(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class ConfidenceLevel(Enum):
    LOW = 0.6
    MEDIUM = 0.75
    HIGH = 0.9
    VERY_HIGH = 0.95


# -------------------------------------------------
# Data Model
# -------------------------------------------------
@dataclass
class CloudProvider:
    name: str
    score: int = 0
    breakdown: Dict[str, int] = field(default_factory=dict)
    pros: List[str] = field(default_factory=list)
    cons: List[str] = field(default_factory=list)
    risks: Dict[str, str] = field(default_factory=dict)


# -------------------------------------------------
# Decision Engine
# -------------------------------------------------
class CloudDecisionEngine:

    # Weightage (Exam-friendly & transparent)
    WEIGHTS = {
        "budget": 0.40,
        "experience": 0.30,
        "project_type": 0.20,
        "region": 0.10
    }

    PROVIDER_CONFIGS = {
        "AWS": {},
        "Azure": {},
        "GCP": {}
    }

    def __init__(self):
        self.providers = {
            name: CloudProvider(name) for name in self.PROVIDER_CONFIGS
        }
        self.decision_trace: List[str] = []

    # -------------------------
    # Evaluation Steps
    # -------------------------
    def _evaluate_budget(self, budget: str):
        scores = {
            "low": {"AWS": 4, "GCP": 3, "Azure": 1},
            "medium": {"AWS": 3, "Azure": 3, "GCP": 3},
            "high": {"Azure": 4, "AWS": 3, "GCP": 2}
        }.get(budget, {})

        for p, s in scores.items():
            points = int(s * self.WEIGHTS["budget"] * 10)
            self.providers[p].score += points
            self.providers[p].breakdown["budget"] = points

        self.decision_trace.append(f"Budget evaluation applied for '{budget}' budget")

    def _evaluate_project(self, project_type: str):
        scores = {
            "student": {"AWS": 4, "GCP": 3, "Azure": 1},
            "startup": {"AWS": 4, "GCP": 3, "Azure": 2},
            "enterprise": {"Azure": 5, "AWS": 4, "GCP": 2},
            "ai": {"GCP": 5, "AWS": 3, "Azure": 3},
            "web": {"AWS": 4, "Azure": 3, "GCP": 3},
            "data": {"GCP": 5, "AWS": 4, "Azure": 3}
        }.get(project_type, {})

        for p, s in scores.items():
            points = int(s * self.WEIGHTS["project_type"] * 10)
            self.providers[p].score += points
            self.providers[p].breakdown["project_type"] = points

        self.decision_trace.append(
            f"Project-type evaluation applied for '{project_type}'"
        )

    def _evaluate_experience(self, experience: str):
        scores = {
            "beginner": {"AWS": 4, "Azure": 2, "GCP": 2},
            "intermediate": {"AWS": 3, "Azure": 3, "GCP": 3},
            "expert": {"GCP": 4, "AWS": 3, "Azure": 3}
        }.get(experience, {})

        for p, s in scores.items():
            points = int(s * self.WEIGHTS["experience"] * 10)
            self.providers[p].score += points
            self.providers[p].breakdown["experience"] = points

        self.decision_trace.append(
            f"Experience evaluation applied for '{experience}'"
        )

    def _evaluate_region(self, region: str):
        scores = {
            "india": {"AWS": 4, "Azure": 4, "GCP": 2},
            "global": {"AWS": 5, "Azure": 3, "GCP": 3}
        }.get(region, {"AWS": 3, "Azure": 3, "GCP": 3})

        for p, s in scores.items():
            points = int(s * self.WEIGHTS["region"] * 10)
            self.providers[p].score += points
            self.providers[p].breakdown["region"] = points

        self.decision_trace.append(f"Region evaluation applied for '{region}'")

    # -------------------------
    # Insights
    # -------------------------
    def _add_insights(self):
        self.providers["AWS"].pros = [
            "Largest service ecosystem",
            "Strong free tier",
            "Beginner friendly"
        ]
        self.providers["AWS"].cons = ["Pricing can be complex"]
        self.providers["AWS"].risks = {
            "cost_overrun": RiskLevel.MEDIUM.value,
            "vendor_lock_in": RiskLevel.MEDIUM.value
        }

        self.providers["Azure"].pros = [
            "Enterprise-ready",
            "Microsoft ecosystem integration"
        ]
        self.providers["Azure"].cons = ["Higher base cost"]
        self.providers["Azure"].risks = {
            "vendor_lock_in": RiskLevel.HIGH.value
        }

        self.providers["GCP"].pros = [
            "Best AI & data tools",
            "Simple pricing"
        ]
        self.providers["GCP"].cons = ["Smaller community"]
        self.providers["GCP"].risks = {
            "enterprise_adoption": RiskLevel.MEDIUM.value
        }

    # -------------------------
    # Final Calculations
    # -------------------------
    def _confidence_score(self):
        scores = sorted([p.score for p in self.providers.values()], reverse=True)
        if len(scores) < 2:
            return ConfidenceLevel.LOW.value

        gap = scores[0] - scores[1]
        return round(min(ConfidenceLevel.VERY_HIGH.value, 0.6 + gap * 0.03), 2)

    def _persona(self, experience: str, project_type: str):
        return f"{experience.capitalize()} {project_type.capitalize()} User"

    # -------------------------
    # Public API
    # -------------------------
    def evaluate(
        self,
        budget: str,
        project_type: str,
        experience: str,
        region: str
    ) -> Dict[str, Any]:

        for p in self.providers.values():
            p.score = 0
            p.breakdown.clear()

        self.decision_trace.clear()

        self._evaluate_budget(budget)
        self._evaluate_project(project_type)
        self._evaluate_experience(experience)
        self._evaluate_region(region)
        self._add_insights()

        recommended = max(self.providers.values(), key=lambda p: p.score)

        return {
            "recommended": recommended.name,
            "persona": self._persona(experience, project_type),
            "confidence_score": self._confidence_score(),
            "decision_trace": self.decision_trace,
            "comparison": {
                p.name: {
                    "score": p.score,
                    "score_breakdown": p.breakdown,
                    "pros": p.pros,
                    "cons": p.cons,
                    "risks": p.risks
                }
                for p in self.providers.values()
            },
            "category_recommendations": {
                "best_for_beginners": "AWS",
                "best_for_enterprise": "Azure",
                "best_for_ai_ml": "GCP"
            }
        }


# -------------------------------------------------
# Backward-compatible function
# -------------------------------------------------
def evaluate_cloud(
    budget: str,
    project_type: str,
    experience: str,
    region: str
) -> Dict[str, Any]:
    engine = CloudDecisionEngine()
    return engine.evaluate(budget, project_type, experience, region)
