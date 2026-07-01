# Project Spotlight

AI-powered browser automation using Playwright and the OpenAI API.

This repository is scaffolded for future development. Application code has not been added yet.

## Project structure

```
project-spotlight/
├── app/                 # Application source (agents, browser automation, config)
│   ├── agents/          # AI agent logic
│   ├── browser/         # Playwright automation helpers
│   └── config/          # Settings and environment loading
├── data/                # Runtime artifacts (gitignored where appropriate)
│   ├── exports/         # Exported results
│   ├── logs/            # Log files
│   └── screenshots/     # Browser captures
├── docs/                # Project documentation
├── scripts/             # Setup and utility scripts
├── tests/               # Test suite
├── .env.example         # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
```

## Prerequisites

- Python 3.11 or newer (3.12 recommended)
- pip

## Python virtual environment (recommended)

Use a project-local virtual environment so dependencies stay isolated from your system Python.

### Windows (PowerShell)

```powershell
cd project-spotlight
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install
```

If script execution is blocked, run once:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### macOS / Linux

```bash
cd project-spotlight
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
playwright install
```

Deactivate the environment when finished:

```powershell
deactivate
```

## Environment variables

1. Copy the example file:

   ```powershell
   copy .env.example .env
   ```

2. Add your OpenAI API key to `.env`.

   `.env` is listed in `.gitignore` and must not be committed.

## Dependencies

| Package        | Purpose                                      |
| -------------- | -------------------------------------------- |
| `openai`       | OpenAI API client for AI-driven decisions    |
| `playwright`   | Browser automation and page interaction      |
| `python-dotenv`| Load secrets from `.env` at runtime          |

## Next steps

- Add application code under `app/`
- Write tests under `tests/`
- Document workflows and architecture in `docs/`

## License

Add a license before publishing or sharing this project.
