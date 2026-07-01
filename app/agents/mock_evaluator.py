"""Mock casting evaluator — temporary stand-in until OpenAI is wired in."""

import re

from app.agents.types import CastingEvaluation

# Labels we look for when pulling project/role names out of a notice.
PROJECT_LABELS = ("project", "production", "title", "show")
ROLE_LABELS = ("role", "character", "part", "seeking")


def _extract_labeled_value(text: str, labels: tuple[str, ...], default: str) -> str:
    """Return the value after a label like 'Project: Night Shift' if found."""
    for label in labels:
        pattern = rf"{label}\s*[:\-]\s*(.+)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).strip().splitlines()[0]
    return default


def _detect_travel_required(text: str) -> bool:
    """Return True when the notice mentions travel."""
    travel_keywords = ("travel required", "must travel", "on location", "filming in")
    lowered = text.lower()
    return any(keyword in lowered for keyword in travel_keywords)


def evaluate_casting_notice(casting_notice: str) -> CastingEvaluation:
    """
    Produce a mock evaluation from plain-text casting notice.

    This does not call OpenAI. It uses simple text parsing plus fixed
    placeholder scores so the rest of the app can be built and tested.
    """
    notice = casting_notice.strip()
    project = _extract_labeled_value(notice, PROJECT_LABELS, "Unknown Project")
    role = _extract_labeled_value(notice, ROLE_LABELS, "Unknown Role")
    travel_required = _detect_travel_required(notice)

    return CastingEvaluation(
        project=project,
        role=role,
        career_score=72,
        casting_fit="Moderate",
        reel_value="Medium",
        travel_required=travel_required,
        recommendation="Consider",
        reason=(
            "Mock evaluation: role aligns with general casting profile, "
            "but full AI review is not enabled yet."
        ),
    )
