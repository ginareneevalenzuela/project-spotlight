"""Launch a browser session with Playwright."""

import time

from playwright.sync_api import sync_playwright

# The page we open for this version's demo.
GOOGLE_URL = "https://www.google.com"

# How long to keep the browser window open before closing.
KEEP_OPEN_SECONDS = 10


def run_browser_demo() -> None:
    """
    Launch Chromium, open Google, wait, then close the browser.

    Uses headed mode so you can see the browser window on screen.
    """
    # sync_playwright() starts the Playwright driver and cleans up when done.
    with sync_playwright() as playwright:
        # headless=False means the browser window is visible (headed mode).
        browser = playwright.chromium.launch(headless=False)

        try:
            # A "page" is one browser tab.
            page = browser.new_page()

            # Go to Google and wait until the page has loaded.
            page.goto(GOOGLE_URL)

            print(f"Browser opened: {GOOGLE_URL}")
            print(f"Keeping browser open for {KEEP_OPEN_SECONDS} seconds...")

            # Pause so you can see the page before we close the browser.
            time.sleep(KEEP_OPEN_SECONDS)
        finally:
            # Always close the browser, even if something goes wrong above.
            browser.close()
            print("Browser closed.")
