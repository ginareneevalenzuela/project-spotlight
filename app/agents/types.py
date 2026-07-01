"""Structured result from a casting notice evaluation."""

from typing import TypedDict


class CastingEvaluation(TypedDict):
    """JSON-serializable fields returned by the casting evaluator."""

    project: str
    role: str
    career_score: int
    recommendation: str
    casting_fit: str
    reel_value: str
    career_builder: str
    reel_builder: str
    relationship_builder: str
    travel_assessment: str
    reason: str
