"""Regenerate the activity panel shown on the profile README."""
import json
import os
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

USER = "saboonikhil"
OUT = Path(__file__).resolve().parents[2] / "assets"
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
THEMES = {
    "dark": dict(a="#0d1117", b="#132a4a", ln="#30363d", fg="#f0f6fc", mu="#a5b8cc", bl="#58a6ff", gr="#3fb950", am="#d29922"),
    "light": dict(a="#ffffff", b="#dbeafe", ln="#d0d7de", fg="#1f2328", mu="#4d5763", bl="#0969da", gr="#1a7f37", am="#9a6700"),
}
H = 412


def get(url, auth=False):
    headers = {"User-Agent": f"{USER}-profile"}
    token = os.environ.get("GITHUB_TOKEN")
    if auth and token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as r:
                return json.load(r)
        except (OSError, ValueError):
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))


def count(kind, query=""):
    q = urllib.parse.quote(f"author:{USER} is:public {query}".strip())
    result = get(f"https://api.github.com/search/{kind}?q={q}&per_page=1", auth=True)
    if result.get("incomplete_results") or not result.get("total_count"):
        raise SystemExit(f"Unreliable count for {kind} {query}; keeping the previous panel")
    return result["total_count"]


def day(value, year=True):
    d = date.fromisoformat(value)
    return f"{d:%b} {d.day}, {d.year}" if year else f"{d:%b} {d.day}"


def span(streak):
    if not streak["length"]:
        return "No active streak"
    same = streak["start"][:4] == streak["end"][:4]
    return f"{day(streak['start'], not same)} – {day(streak['end'])}"


def text(x, y, s, size, color, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{s}</text>'


def render(t, s, counts):
    cur, best = s["currentStreak"], s["longestStreak"]
    ratio = cur["length"] / best["length"] if best["length"] else 0
    r, cy = 56, 158
    circ = 2 * 3.14159265 * r
    b = [f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["a"]}"/><stop offset="1" stop-color="{t["b"]}"/></linearGradient></defs>',
         f'<rect x=".5" y=".5" width="879" height="{H - 1}" rx="16" fill="url(#g)" stroke="{t["ln"]}"/>',
         f'<path d="M38 50h5l4-11 6 20 4-9h3" fill="none" stroke="{t["bl"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
         text(72, 58, "GitHub activity", 22, t["fg"], 700)]
    for x, num, label, sub in ((170, s["totalContributions"], "Total contributions", f"Since {day(s['firstContribution'])}"),
                               (710, best["length"], "Longest streak", span(best))):
        b += [text(x, 172, f"{num:,}", 40, t["fg"], 700, "middle"), text(x, 210, label, 18, t["fg"], 600, "middle"),
              text(x, 238, sub, 15, t["mu"], 400, "middle")]
    for x in (305, 575):
        b.append(f'<line x1="{x}" y1="118" x2="{x}" y2="246" stroke="{t["ln"]}"/>')
    b.append(f'<circle cx="440" cy="{cy}" r="{r}" fill="none" stroke="{t["ln"]}" stroke-width="7"/>')
    if ratio:
        b.append(f'<circle cx="440" cy="{cy}" r="{r}" fill="none" stroke="{t["am"]}" stroke-width="7" stroke-linecap="round" '
                 f'stroke-dasharray="{circ * ratio:.1f} {circ:.1f}" transform="rotate(-90 440 {cy})"/>')
    b += [text(440, cy + 8, f"{cur['length']:,}", 36, t["fg"], 700, "middle"),
          text(440, cy + 32, "day" if cur["length"] == 1 else "days", 14, t["mu"], 400, "middle"),
          text(440, 252, "Current streak", 18, t["am"], 650, "middle"),
          f'<line x1="38" y1="284" x2="842" y2="284" stroke="{t["ln"]}"/>']
    for i, (label, num) in enumerate(counts):
        x = 38 + i * 210
        b += [f'<rect x="{x}" y="312" width="28" height="4" rx="2" fill="{t["bl"]}"/>',
              text(x, 352, f"{num:,}", 28, t["fg"], 700), text(x, 380, label, 16, t["mu"])]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{H}" viewBox="0 0 880 {H}" role="img" '
            f'aria-label="GitHub activity" font-family="{FONT}">' + "".join(b) + "</svg>\n")


def main():
    s = get(f"https://streak-stats.demolab.com/?user={USER}&type=json")
    if not s.get("totalContributions"):
        raise SystemExit("No contribution data; keeping the previous panel")
    first, today = date.fromisoformat(s["firstContribution"]), date.today()
    years = today.year - first.year - ((today.month, today.day) < (first.month, first.day))
    counts = [("public commits", count("commits")), ("pull requests opened", count("issues", "is:pr")),
              ("issues opened", count("issues", "is:issue")), ("years on GitHub", years)]
    panels = {name: render(theme, s, counts) for name, theme in THEMES.items()}
    for name, svg in panels.items():
        (OUT / f"activity-panel-{name}.svg").write_text(svg, encoding="utf-8")


if __name__ == "__main__":
    main()
