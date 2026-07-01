"""OpenAI API client for Project Spotlight casting analysis."""

import os

from dotenv import load_dotenv
from openai import OpenAI

# Step 1: Load environment variables from a .env file in the project root.
# This lets us keep secrets out of source code.
load_dotenv()

# Default model used when OPENAI_MODEL is not set in .env.
DEFAULT_MODEL = "gpt-4o"


def _get_api_key() -> str:
    """
    Read the OpenAI API key from the environment.

    Raises:
        ValueError: If the key is missing or still set to the placeholder value.
    """
    api_key = os.getenv("OPENAI_API_KEY", "").strip()

    # Step 2: Make sure a real key exists before calling the API.
    if not api_key or api_key == "your_openai_api_key_here":
        raise ValueError(
            "OPENAI_API_KEY is missing. Copy .env.example to .env and add your key."
        )

    return api_key


def _create_client() -> OpenAI:
    """Create an OpenAI client using the API key from .env."""
    # Step 3: Build the client that will talk to OpenAI's servers.
    return OpenAI(api_key=_get_api_key())


def analyze_casting_notice(casting_notice: str, system_prompt: str) -> str:
    """
    Send a casting notice to OpenAI and return the model's text response.

    Args:
        casting_notice: Plain-text casting call or breakdown from the user.
        system_prompt: Instructions that tell the model how to analyze the notice.

    Returns:
        The assistant's response text from the Chat Completions API.
    """
    # Step 4: Validate inputs before making a network request.
    if not casting_notice or not casting_notice.strip():
        raise ValueError("casting_notice must contain text to analyze.")

    if not system_prompt or not system_prompt.strip():
        raise ValueError("system_prompt must contain instructions for the model.")

    # Step 5: Create the OpenAI client (reads OPENAI_API_KEY from .env).
    client = _create_client()

    # Step 6: Choose the model. .env can override this with OPENAI_MODEL.
    model = os.getenv("OPENAI_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL

    # Step 7: Call the Chat Completions API.
    # - system message: how the assistant should behave
    # - user message: the casting notice to analyze
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": casting_notice.strip()},
        ],
    )

    # Step 8: Extract the assistant's text from the response object.
    message = response.choices[0].message
    return message.content or ""
