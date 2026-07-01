"""Project Spotlight — entry point (Version 0.0.2)."""

from app.browser import run_browser_demo


def print_banner() -> None:
    """Print the Project Spotlight startup banner."""
    print("==================================")
    print("PROJECT SPOTLIGHT")
    print("AI Talent Manager")
    print("Version 0.0.2")
    print("System Ready")
    print("==================================")


def main() -> None:
    """Show the banner, then run the browser demo."""
    print_banner()
    run_browser_demo()


if __name__ == "__main__":
    main()
