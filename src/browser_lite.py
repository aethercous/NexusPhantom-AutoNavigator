from __future__ import annotations
from urllib.parse import urljoin
import httpx
from bs4 import BeautifulSoup

def open_page(url: str) -> dict:
    with httpx.Client(follow_redirects=True, timeout=30.0, headers={"User-Agent": "NexusPhantom-AutoNavigator/1.0"}) as c:
        r = c.get(url)
        r.raise_for_status()
        html = r.text
        final = str(r.url)
    soup = BeautifulSoup(html, "lxml")
    title = (soup.title.string or "").strip() if soup.title else ""
    for t in soup(["script", "style", "noscript"]):
        t.decompose()
    text = " ".join(soup.get_text(" ", strip=True).split())[:6000]
    links = []
    for a in soup.find_all("a", href=True):
        label = a.get_text(" ", strip=True) or a["href"]
        href = urljoin(final, a["href"])
        if href.startswith("http"):
            links.append({"label": label[:120], "url": href.split("#")[0]})
    # dedupe
    seen = set()
    uniq = []
    for L in links:
        if L["url"] not in seen:
            seen.add(L["url"])
            uniq.append(L)
    return {"url": final, "title": title, "text": text, "links": uniq[:40]}
