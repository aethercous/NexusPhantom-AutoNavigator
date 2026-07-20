from __future__ import annotations
import json
from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL

def decide(goal: str, page: dict) -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY missing — see DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    link_lines = "\n".join(f"{i}. {L['label']} -> {L['url']}" for i, L in enumerate(page["links"]))
    prompt = (
        f"Goal: {goal}\nCurrent URL: {page['url']}\nTitle: {page['title']}\n"
        f"Text snippet: {page['text'][:2500]}\nLinks:\n{link_lines}\n\n"
        "Return JSON: {\"done\": bool, \"reason\": string, \"next_url\": string|null, \"confidence\": float}."
    )
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are NexusPhantom AutoNavigator. Choose carefully; stop when goal is met."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return json.loads(resp.choices[0].message.content or "{}")
