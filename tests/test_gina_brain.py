"""Tests for the Gina Brain rules engine."""

import unittest

from app.agents.gina_brain import evaluate_casting_notice

# A strong TV role that should score in Gina's top recommendation tier.
DETECTIVE_TV_NOTICE = """
Project: Night Shift
Role: Detective Morales
Streaming TV series (SAG). Recurring guest star. Studio production.
Travel and lodging provided. Filming in Atlanta.
"""

# Theater with long rehearsals and no reel-friendly keywords.
THEATER_NOTICE = """
Project: Small Town Drama
Role: Ensemble Member
Theater stage production with an extended rehearsal period.
Eight-week rehearsal schedule. Local stage work only.
"""

# Short film with attorney/thriller reel material but fewer career signals.
ATTORNEY_SHORT_FILM_NOTICE = """
Project: Legal Edge
Role: Attorney
Proof of concept short film. SAG feature festival project.
Attorney role in a thriller with fast-paced dialogue.
"""


class TestGinaBrain(unittest.TestCase):
    """Sample evaluations that show Gina Brain scoring behaves as expected."""

    def test_detective_recurring_tv_scores_submit_immediately(self) -> None:
        """Detective recurring TV with covered travel should score 90+."""
        result = evaluate_casting_notice(DETECTIVE_TV_NOTICE)

        self.assertGreaterEqual(result["career_score"], 90)
        self.assertEqual(result["recommendation"], "Submit Immediately")
        self.assertEqual(result["casting_fit"], "High")
        self.assertIn(result["reel_value"], ("Medium", "High"))

    def test_theater_long_rehearsal_scores_pass(self) -> None:
        """Theater with long rehearsal and no reel value should score under 60."""
        result = evaluate_casting_notice(THEATER_NOTICE)

        self.assertLess(result["career_score"], 60)
        self.assertEqual(result["recommendation"], "Pass")
        self.assertEqual(result["casting_fit"], "Low")
        self.assertEqual(result["reel_value"], "None")

    def test_attorney_short_film_is_good_opportunity(self) -> None:
        """Attorney short film with strong reel value should reach Good Opportunity."""
        result = evaluate_casting_notice(ATTORNEY_SHORT_FILM_NOTICE)

        self.assertGreaterEqual(result["career_score"], 70)
        self.assertIn(
            result["recommendation"],
            ("Good Opportunity", "Strong Submit", "Submit Immediately"),
        )
        self.assertEqual(result["casting_fit"], "High")
        self.assertEqual(result["reel_value"], "High")


if __name__ == "__main__":
    unittest.main()
