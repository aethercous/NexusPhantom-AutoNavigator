# Directions — NexusPhantom-AutoNavigator

## What this is
Lightweight autonomous navigator agent (HTTP + HTML, no heavy browser). Given a start URL and a goal, it repeatedly chooses the best next link until the goal is satisfied or steps run out.

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` → `OPENAI_API_KEY`

## Run
```bash
python -m src.main navigate https://example.com --goal "Confirm this is the Example Domain page"
```

## API keys
| Variable | Required | Source |
|----------|----------|--------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |

## Note
This is an HTTP navigator (not Playwright). For JS-heavy sites, pair with a browser tool yourself.
