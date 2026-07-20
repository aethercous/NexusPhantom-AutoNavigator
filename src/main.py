from __future__ import annotations
import json
from pathlib import Path
import typer
from rich import print
from .browser_lite import open_page
from .phantom import decide

app = typer.Typer()

@app.command()
def navigate(start: str, goal: str = typer.Option(...), steps: int = typer.Option(5), out: Path | None = None):
    trail = []
    url = start
    for i in range(steps):
        print(f"[cyan]Step {i+1}[/cyan] {url}")
        page = open_page(url)
        decision = decide(goal, page)
        trail.append({"url": page["url"], "title": page["title"], "decision": decision})
        print(decision)
        if decision.get("done"):
            break
        nxt = decision.get("next_url")
        if not nxt:
            break
        url = nxt
    payload = json.dumps({"goal": goal, "trail": trail}, indent=2)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload)
        print(f"[green]Wrote[/green] {out}")
    else:
        print(payload)

if __name__ == "__main__":
    app()
