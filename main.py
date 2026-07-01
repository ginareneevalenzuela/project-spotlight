"""Project Spotlight — entry point (Version 0.0.5)."""

import json

from app.agents.evaluator import evaluate

# Sample notice designed to trigger Gina Brain's best-fit rules.
SAMPLE_CASTING_NOTICE = """
Project: Night Shift
Type: Streaming TV Series (SAG)
Role: Detective Morales
Seeking a grounded authority figure with fast-paced dialogue experience.
Recurring guest star on a studio-backed pilot.
Travel and lodging provided. Filming in Atlanta.
"""


def print_banner() -> None:
    """Print the Project Spotlight startup banner."""
    print("==================================")
    print("PROJECT SPOTLIGHT")
    print("AI Talent Manager")
    print("Version 0.0.5")
    print("System Ready")
    print("==================================")


def run_evaluator_demo() -> None:
    """Run the Gina Brain evaluator and print the JSON result."""
    print("\nGina Brain Rules Engine\n")
    print("Sample casting notice:")
    print(SAMPLE_CASTING_NOTICE.strip())
    print("\nEvaluation result:\n")
    result = evaluate(SAMPLE_CASTING_NOTICE)
    print(json.dumps(result, indent=2))


def main() -> None:
    """Show the banner and run a sample notice through the evaluator."""
    print_banner()
    run_evaluator_demo()


if __name__ == "__main__":
    main()
