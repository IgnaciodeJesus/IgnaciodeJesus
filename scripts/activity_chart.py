"""Genera assets/activity-{light,dark}.svg con las contribuciones públicas de GitHub.

Solo usa la biblioteca estándar. Lee GH_TOKEN del entorno (en GitHub Actions, el
token automático del workflow). Si la API falla, termina con error y no toca los SVG.
"""
import json
import os
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

USER = "IgnaciodeJesus"
WEEKS = 26
OUT = Path(__file__).resolve().parent.parent / "assets"
QUERY = """query($login:String!){user(login:$login){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"""

W, H = 840, 290
LEFT, RIGHT, TOP, BASE = 56, 24, 112, 250
THEMES = {
    "light": dict(bg="#ffffff", border="#d1d9e0", ink="#1f2328", muted="#59636e", grid="#e6eaef", bar="#257de0"),
    "dark": dict(bg="#0d1117", border="#3d444d", ink="#f0f6fc", muted="#9198a1", grid="#21262d", bar="#338ced"),
}


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GH_TOKEN']}", "User-Agent": "profile-activity-chart"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.load(resp)
    if body.get("errors"):
        sys.exit(f"GitHub API: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def axis_step(peak):
    """Paso redondo que deja como mucho 4 divisiones."""
    size = 1
    while True:
        for m in (1, 2, 5):
            if peak <= 4 * m * size:
                return m * size
        size *= 10


def render(cal, theme):
    c = THEMES[theme]
    days = [d for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = [
        (date.fromisoformat(w["contributionDays"][0]["date"]), sum(d["contributionCount"] for d in w["contributionDays"]))
        for w in cal["weeks"]
    ][-WEEKS:]
    peak = max(n for _, n in weeks)
    step = axis_step(max(peak, 1))
    top = -(-max(peak, 1) // step) * step
    y = lambda n: BASE - (BASE - TOP) * n / top
    slot = (W - LEFT - RIGHT) / len(weeks)
    bw = min(20, slot - 8)
    stats = [
        (f"{cal['totalContributions']:,}", "contributions, last 12 months"),
        (str(sum(d["contributionCount"] > 0 for d in days)), "active days, last 12 months"),
        (f"{peak:,}", f"busiest week, last {WEEKS} weeks"),
    ]
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
        '<title id="t">GitHub activity</title>',
        '<desc id="d">' + "; ".join(f"{v} {k}" for v, k in stats) + ". Weekly totals: "
        + ", ".join(f"{d.isoformat()}: {n}" for d, n in weeks) + "</desc>",
        "<style>text{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif}"
        f".v{{font-size:26px;font-weight:600;fill:{c['ink']}}}.l{{font-size:12px;fill:{c['muted']}}}"
        f".c{{font-size:12px;font-weight:600;fill:{c['ink']}}}</style>",
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="8" fill="{c["bg"]}" stroke="{c["border"]}"/>',
    ]
    for i, (value, label) in enumerate(stats):
        x = 24 + i * 270
        o.append(f'<text class="v" x="{x}" y="42">{value}</text><text class="l" x="{x}" y="62">{label}</text>')
    for n in range(0, top + 1, step):
        o.append(f'<line x1="{LEFT}" x2="{W - RIGHT}" y1="{y(n):.1f}" y2="{y(n):.1f}" stroke="{c["grid"] if n else c["border"]}"/>')
        o.append(f'<text class="l" x="{LEFT - 8}" y="{y(n) + 4:.1f}" text-anchor="end">{n}</text>')
    labelled = False
    for i, (start, n) in enumerate(weeks):
        mid = LEFT + slot * (i + 0.5)
        if n:
            h = BASE - y(n)
            r = min(4, h)
            x = mid - bw / 2
            o.append(
                f'<path fill="{c["bar"]}" d="M{x:.1f} {BASE}v{-(h - r):.1f}q0 {-r:.1f} {r:.1f} {-r:.1f}h{bw - 2 * r:.1f}'
                f'q{r:.1f} 0 {r:.1f} {r:.1f}v{h - r:.1f}z"/>'
            )
            if n == peak and not labelled:
                labelled = True
                o.append(f'<text class="c" x="{mid:.1f}" y="{y(n) - 6:.1f}" text-anchor="middle">{n}</text>')
        # Etiqueta de mes en la semana que contiene el día 1
        end = start + timedelta(days=6)
        if start.day == 1 or end.month != start.month:
            o.append(f'<text class="l" x="{mid:.1f}" y="{BASE + 20}" text-anchor="middle">{end:%b}</text>')
    o.append(f'<text class="l" x="{LEFT}" y="{TOP - 18}">Contributions per week</text></svg>')
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    calendar = fetch()
    images = {t: render(calendar, t) for t in THEMES}
    OUT.mkdir(exist_ok=True)
    for t, svg in images.items():
        (OUT / f"activity-{t}.svg").write_text(svg, encoding="utf-8", newline="\n")
