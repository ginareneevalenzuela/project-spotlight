"""AI Casting Evaluator — public entry point for casting notice analysis."""

import json

from app.agents.gina_brain import evaluate_casting_notice as _evaluate_with_gina_brain
from app.agents.types import CastingEvaluation

# OpenAI client is available in app.agents.openai_client.analyze_casting_notice.
# Gina Brain remains the default fallback until AI parsing is wired in here.


def evaluate(casting_notice: str) -> CastingEvaluation:
    """
    Evaluate a casting notice and return structured results.

    Args:
        casting_notice: Plain-text casting call or breakdown.

    Returns:
        A dictionary with project, role, scores, and recommendation fields.
    """
    if not casting_notice or not casting_notice.strip():
        raise ValueError("casting_notice must contain text to evaluate.")

    # Gina Brain applies rule-based scoring today.
    # OpenAI can replace this backend later without changing callers.
    return _evaluate_with_gina_brain(casting_notice)


def evaluate_json(casting_notice: str, *, indent: int = 2) -> str:
    """
    Evaluate a casting notice and return a JSON string.

    Args:
        casting_notice: Plain-text casting call or breakdown.
        indent: Spaces used when formatting the JSON output.

    Returns:
        Pretty-printed JSON with evaluation fields.
    """
    result = evaluate(casting_notice)
    return json.dumps(result, indent=indent)
