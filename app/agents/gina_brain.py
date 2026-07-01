"""Gina Brain — rule-based scoring engine for Gina's acting career."""

import re

from app.agents.types import CastingEvaluation

# Starting score before keyword bonuses and penalties are applied.
BASE_SCORE = 40

# Labels used to pull project and role names out of a plain-text notice.
PROJECT_LABELS = ("project", "production", "title", "show")
ROLE_LABELS = ("role", "character", "part", "seeking")

# Role types that fit Gina's casting profile well.
ROLE_FIT_KEYWORDS: dict[str, int] = {
    "detective": 8,
    "attorney": 8,
    "police": 7,
    "medical": 7,
    "therapist": 6,
    "teacher": 6,
    "professional woman": 5,
    "mom": 5,
    "corporate": 5,
    "government": 5,
    "social worker": 6,
}

# Project formats and credits that help build a strong TV/film career.
CAREER_KEYWORDS: dict[str, int] = {
    "tv": 6,
    "streaming": 7,
    "feature": 8,
    "sag": 8,
    "co-star": 7,
    "guest star": 6,
    "recurring": 9,
    "studio": 7,
    "festival": 4,
    "proof of concept": 3,
}

# Content traits that add strong reel material.
REEL_KEYWORDS: dict[str, int] = {
    "detective": 6,
    "attorney": 6,
    "medical": 5,
    "workplace comedy": 5,
    "thriller": 5,
    "sci-fi": 4,
    "fast-paced dialogue": 4,
    "authority figure": 5,
}

# Signals that a job may build industry relationships over time.
RELATIONSHIP_KEYWORDS: dict[str, int] = {
    "recurring": 6,
    "series regular": 8,
    "guest star": 4,
    "franchise": 6,
    "network": 5,
    "pilot": 4,
    "returning": 5,
}

THEATER_KEYWORDS = ("theater", "theatre", "stage play", "stage production")
EXCEPTIONAL_THEATER_KEYWORDS = (
    "broadway",
    "tony",
    "pulitzer",
    "west end",
    "exceptional",
    "award-winning",
)

LONG_REHEARSAL_KEYWORDS = (
    "long rehearsal",
    "extended rehearsal",
    "weeks of rehearsal",
    "6-week rehearsal",
    "six-week rehearsal",
    "8-week rehearsal",
    "eight-week rehearsal",
)

TRAVEL_REQUIRED_KEYWORDS = (
    "travel required",
    "must travel",
    "on location",
    "filming in",
    "shooting in",
)

TRAVEL_COVERED_KEYWORDS = (
    "travel provided",
    "lodging provided",
    "travel and lodging",
    "travel & lodging",
    "flight provided",
    "hotel provided",
    "travel covered",
    "lodging covered",
    "per diem",
    "travel paid",
    "lodging paid",
)


def _extract_labeled_value(text: str, labels: tuple[str, ...], default: str) -> str:
    """Return text after a label such as 'Project: Night Shift'."""
    for label in labels:
        pattern = rf"{label}\s*[:\-]\s*(.+)"
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).strip().splitlines()[0]
    return default


def _find_matches(text: str, keywords: dict[str, int]) -> list[tuple[str, int]]:
    """Return every keyword found in the notice along with its point value."""
    lowered = text.lower()
    matches: list[tuple[str, int]] = []
    for keyword, points in keywords.items():
        if keyword in lowered:
            matches.append((keyword, points))
    return matches


def _sum_points(matches: list[tuple[str, int]]) -> int:
    """Add up the points from a list of keyword matches."""
    return sum(points for _, points in matches)


def _describe_matches(label: str, matches: list[tuple[str, int]]) -> str:
    """Turn matched keywords into a short human-readable summary."""
    if not matches:
        return f"No strong {label} signals found."
    parts = [f"{keyword} (+{points})" for keyword, points in matches]
    return ", ".join(parts)


def _casting_fit_label(role_points: int) -> str:
    """
    Label casting fit using role-fit points only.

    These thresholds are separate from the overall career_score.
    """
    if role_points >= 15:
        return "Excellent"
    if role_points >= 8:
        return "High"
    if role_points >= 4:
        return "Medium"
    return "Low"


def _reel_value_label(reel_points: int) -> str:
    """
    Label reel value using reel-builder points only.

    These thresholds are separate from the overall career_score.
    """
    if reel_points >= 12:
        return "High"
    if reel_points >= 6:
        return "Medium"
    if reel_points >= 1:
        return "Low"
    return "None"


def _assess_travel(text: str) -> tuple[int, str]:
    """
    Score travel logistics.

    Travel is not auto-rejected when lodging or travel is provided.
    """
    lowered = text.lower()
    travel_mentioned = any(keyword in lowered for keyword in TRAVEL_REQUIRED_KEYWORDS)
    travel_covered = any(keyword in lowered for keyword in TRAVEL_COVERED_KEYWORDS)

    if not travel_mentioned:
        return 0, "No travel requirement mentioned."

    if travel_covered:
        return 3, "Travel required, but travel/lodging appears covered — acceptable."

    return -5, "Travel required with no clear travel/lodging support — review logistics."


def _theater_penalty(text: str) -> tuple[int, str]:
    """Penalize theater unless the notice looks exceptional."""
    lowered = text.lower()
    if not any(keyword in lowered for keyword in THEATER_KEYWORDS):
        return 0, ""

    if any(keyword in lowered for keyword in EXCEPTIONAL_THEATER_KEYWORDS):
        return 0, "Theater project flagged as exceptional — no penalty applied."

    return -12, "Theater project penalty applied unless production is exceptional."


def _rehearsal_penalty(text: str) -> tuple[int, str]:
    """Penalize long rehearsal commitments."""
    lowered = text.lower()
    if any(keyword in lowered for keyword in LONG_REHEARSAL_KEYWORDS):
        return -10, "Long rehearsal commitment penalty applied."
    return 0, ""


def _recommendation_for_score(score: int) -> str:
    """Map the final career score to Gina's action level."""
    if score >= 90:
        return "Submit Immediately"
    if score >= 80:
        return "Strong Submit"
    if score >= 70:
        return "Good Opportunity"
    if score >= 60:
        return "Consider"
    return "Pass"


def _build_reason(
    role_matches: list[tuple[str, int]],
    career_matches: list[tuple[str, int]],
    reel_matches: list[tuple[str, int]],
    relationship_matches: list[tuple[str, int]],
    travel_assessment: str,
    penalty_notes: list[str],
    score: int,
    recommendation: str,
) -> str:
    """Build a plain-English summary of how the score was calculated."""
    parts = [
        f"Gina Brain rules engine score: {score} ({recommendation}).",
        f"Casting fit: {_describe_matches('role-fit', role_matches)}",
        f"Career builder: {_describe_matches('career', career_matches)}",
        f"Reel builder: {_describe_matches('reel', reel_matches)}",
        f"Relationship builder: {_describe_matches('relationship', relationship_matches)}",
        f"Travel: {travel_assessment}",
    ]
    parts.extend(note for note in penalty_notes if note)
    return " ".join(parts)


def evaluate_casting_notice(casting_notice: str) -> CastingEvaluation:
    """
    Evaluate a plain-text casting notice using Gina's rule-based career logic.

    Returns structured JSON-ready fields with scores, recommendations, and reasons.
    """
    notice = casting_notice.strip()
    lowered_notice = notice.lower()

    project = _extract_labeled_value(notice, PROJECT_LABELS, "Unknown Project")
    role = _extract_labeled_value(notice, ROLE_LABELS, "Unknown Role")

    # Match keywords in each scoring category.
    role_matches = _find_matches(lowered_notice, ROLE_FIT_KEYWORDS)
    career_matches = _find_matches(lowered_notice, CAREER_KEYWORDS)
    reel_matches = _find_matches(lowered_notice, REEL_KEYWORDS)
    relationship_matches = _find_matches(lowered_notice, RELATIONSHIP_KEYWORDS)

    role_points = _sum_points(role_matches)
    career_points = _sum_points(career_matches)
    reel_points = _sum_points(reel_matches)
    relationship_points = _sum_points(relationship_matches)

    travel_points, travel_assessment = _assess_travel(lowered_notice)
    theater_points, theater_note = _theater_penalty(lowered_notice)
    rehearsal_points, rehearsal_note = _rehearsal_penalty(lowered_notice)

    penalty_notes = [note for note in (theater_note, rehearsal_note) if note]

    # Combine all scoring pieces into one final 0-100 score.
    raw_score = (
        BASE_SCORE
        + role_points
        + career_points
        + reel_points
        + relationship_points
        + travel_points
        + theater_points
        + rehearsal_points
    )
    career_score = max(0, min(100, raw_score))
    recommendation = _recommendation_for_score(career_score)

    return CastingEvaluation(
        project=project,
        role=role,
        career_score=career_score,
        recommendation=recommendation,
        casting_fit=_casting_fit_label(role_points),
        reel_value=_reel_value_label(reel_points),
        career_builder=_describe_matches("career", career_matches),
        reel_builder=_describe_matches("reel", reel_matches),
        relationship_builder=_describe_matches("relationship", relationship_matches),
        travel_assessment=travel_assessment,
        reason=_build_reason(
            role_matches,
            career_matches,
            reel_matches,
            relationship_matches,
            travel_assessment,
            penalty_notes,
            career_score,
            recommendation,
        ),
    )
