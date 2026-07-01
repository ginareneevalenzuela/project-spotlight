"""Project Spotlight — entry point (Version 0.0.7)."""

import json

from app.agents.evaluator import evaluate

# Fallback notice used when the user presses Enter without pasting anything.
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
    print("Version 0.0.7")
    print("System Ready")
    print("==================================")


def read_casting_notice() -> str:
    """
    Read a multi-line casting notice from the terminal.

    The user pastes text line by line, then types END on its own line to finish.
    If nothing was pasted, return the sample notice instead.
    """
    print("\nPaste a casting notice below.")
    print("Type END on its own line when you are finished.\n")

    lines: list[str] = []

    # Keep reading lines until the user types END.
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)

    pasted_notice = "\n".join(lines).strip()

    # Use the built-in sample if the user did not paste anything.
    if not pasted_notice:
        print("\nNo notice pasted. Using the sample casting notice instead.\n")
        return SAMPLE_CASTING_NOTICE.strip()

    return pasted_notice


def print_evaluation(casting_notice: str) -> None:
    """Send the notice to the evaluator and print the JSON result."""
    print("\nEvaluating casting notice...\n")
    result = evaluate(casting_notice)
    print(json.dumps(result, indent=2))


def main() -> None:
    """Show the banner, read a notice, and print the evaluation."""
    print_banner()
    casting_notice = read_casting_notice()
    print_evaluation(casting_notice)


if __name__ == "__main__":
    main()
