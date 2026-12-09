"""Refresh the contribution calendar from GitHub GraphQL; publish aggregate data only."""
import datetime as dt
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET

OWNER = "electricwolfemarshmallowhypertext"
ROOT = Path(__file__).resolve().parents[1]
PALETTE = dict(zip(("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE",
                    "THIRD_QUARTILE", "FOURTH_QUARTILE"),
                   ("#252525", "#46602B", "#769936", "#A4D64C", "#C9FF58")))
QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
}"""
MARKER = '<path d="M24 284H936"'

def fetch_calendar():
    token = os.environ["PROFILE_READ_TOKEN"]
    request = Request("https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": OWNER}}).encode(),
        headers={"Authorization": "Bearer " + token,
                 "Content-Type": "application/json", "User-Agent": "profile-calendar"},
        method="POST")
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError("GitHub GraphQL rejected the contribution query")
    return result["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def render(calendar, stack, proof):
    weeks = calendar["weeks"]
    total = calendar["totalContributions"]
    days = [day for week in weeks for day in week["contributionDays"]]
    dates = [dt.date.fromisoformat(day["date"]) for day in days]
    if (not 52 <= len(weeks) <= 54 or not 364 <= len(days) <= 367
            or len(set(dates)) != len(days)
            or any(b - a != dt.timedelta(days=1) for a, b in zip(dates, dates[1:]))
            or any(type(d["contributionCount"]) is not int or d["contributionCount"] < 0
                   or d["contributionLevel"] not in PALETTE
                   or d["weekday"] != (date.weekday() + 1) % 7
                   for d, date in zip(days, dates))
            or total != sum(day["contributionCount"] for day in days)):
        raise ValueError("Incomplete or inconsistent contribution calendar")
    stamp = dates[-1].isoformat()
    period = f"{dates[0].isoformat()} – {stamp}"
    step = 17.0 if len(weeks) <= 53 else 16.7
    out = [
        '<path d="M24 284H936" stroke="#393939"/>',
        '<text x="24" y="307" class="label">GITHUB CONTRIBUTION ACTIVITY</text>',
        f'<text x="936" y="307" class="muted" text-anchor="end">{total:,} contributions · trailing 12 months</text>',
    ]
    month = None
    for col, week in enumerate(weeks):
        entries = week["contributionDays"]
        x = 37 + col * step
        for day in entries:
            date = dt.date.fromisoformat(day["date"])
            if month != date.month:
                if col < len(weeks) - 1:
                    out.append(f'<text x="{x:.1f}" y="331" class="month">{date:%b}</text>')
                month = date.month
            y = 340 + day["weekday"] * 17.5
            count = day["contributionCount"]
            color = PALETTE[day["contributionLevel"]]
            motion = (f' class="activity-cell" style="animation-delay:-{7-col*.12:.2f}s"'
                      if count > 0 else "")
            out.append(f'<rect{motion} x="{x:.1f}" y="{y:.1f}" width="13" height="13.5" rx="2" fill="{color}"><title>{date}: {count} contributions</title></rect>')
    for row, name in ((1, "M"), (3, "W"), (5, "F")):
        out.append(f'<text x="24" y="{350 + row * 17.5:.1f}" class="month">{name}</text>')
    out.append(f'<text x="24" y="481" class="muted">GitHub GraphQL · {period}</text>')
    out.append('<text x="813" y="481" class="month">Less</text>')
    for i, color in enumerate(PALETTE.values()):
        out.append(f'<rect x="{839 + i * 16}" y="470" width="12" height="12" rx="2" fill="{color}"/>')
    out.append('<text x="923" y="481" class="month">More</text></svg>')
    if stack.count(MARKER) != 1:
        raise ValueError("Stack layout changed")
    stack = stack.split(MARKER, 1)[0] + "\n".join(out) + "\n"
    proof, n = re.subn(r'(<text x="28" y="187" font-size="70" font-weight="700">)[0-9,]+(</text>)',
                       lambda m: m[1] + f"{total:,}" + m[2], proof)
    if n != 1:
        raise ValueError("Proof layout changed")
    proof, n = re.subn(r'WORK / \d{4}\.\d{2}\.\d{2}', "WORK / " + stamp.replace("-", "."), proof)
    if n != 1:
        raise ValueError("Proof date missing")
    ET.fromstring(stack)
    ET.fromstring(proof)
    return stack, proof

def main():
    assets = ROOT / "assets"
    stack_path, proof_path = assets / "stack-animated.svg", assets / "proof.svg"
    stack, proof = render(fetch_calendar(), stack_path.read_text(), proof_path.read_text())
    stack_path.write_text(stack)
    proof_path.write_text(proof)

if __name__ == "__main__":
    main()
