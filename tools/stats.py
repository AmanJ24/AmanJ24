"""Draws the live scenes from real GitHub data and refreshes the numbers in README.md.
Needs GITHUB_TOKEN. Run by .github/workflows/stats.yml once a day, or by hand:
    GITHUB_TOKEN=$(gh auth token) python3 tools/stats.py
"""
import collections
import datetime as dt
import json
import os
import re
import urllib.request

from pixel import *

LOGIN = "AmanJ24"
GREENS = ["#2A2F74", "#1B6B52", "#22A05F", "#3FDB72", "#C6FF8A"]  # one hue, dark to light
STEPS = [1, 3, 9, 20]  # contributions needed for each brighter tile
PULLS = [("monkeytypegame", "monkeytype", 8549), ("monkeytypegame", "monkeytype", 8551)]
MONTHS = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def query(q):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "profile-readme"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        raise SystemExit(f"GitHub API error: {out['errors']}")
    return out["data"]


def fetch():
    days_q = "contributionCalendar{totalContributions weeks{contributionDays{date contributionCount weekday}}}"
    first = query(f'{{user(login:"{LOGIN}"){{createdAt}}}}')["user"]["createdAt"][:4]
    this_year = dt.datetime.now(dt.timezone.utc).year
    years = "".join(f'y{y}:contributionsCollection(from:"{y}-01-01T00:00:00Z",to:"{y}-12-31T23:59:59Z"){{{days_q}}}' for y in range(int(first), this_year + 1))
    pulls = "".join(f'p{n}:repository(owner:"{o}",name:"{r}"){{pullRequest(number:{n}){{state}}}}' for o, r, n in PULLS)
    data = query(f'{{user(login:"{LOGIN}"){{now:contributionsCollection{{totalCommitContributions totalPullRequestContributions {days_q}}} {years}'
                 "repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){totalCount nodes{languages(first:10){edges{size node{name}}}}}}" + pulls + "}")
    return data


def streaks(all_days, today):
    """Longest run ever, and the run still alive today (an empty today does not break it yet)."""
    longest = run = 0
    for d in sorted(k for k in all_days if k <= today):
        run = run + 1 if all_days[d] else 0
        longest = max(longest, run)
    day, current = dt.date.fromisoformat(today), 0
    if not all_days.get(today):
        day -= dt.timedelta(1)
    while all_days.get(day.isoformat()):
        current, day = current + 1, day - dt.timedelta(1)
    return longest, current


def tier(n):
    return sum(n >= s for s in STEPS)


def world_map(weeks, total):
    """Contribution calendar. The hero walks along the top and each week hops as he passes."""
    def draw(name, w, weeks, x0, title):
        cell, n, loop = 21, len(weeks), 16
        css = f"@keyframes hop{{0%,3%{{transform:none}}1%{{transform:translateY(-6px)}}}}.c{{animation:hop {loop}s steps(3) infinite}}"
        css += f"@keyframes trek{{0%{{transform:translateX(0)}}92%,100%{{transform:translateX({(n - 2) * cell}px)}}}}.trek{{animation:trek {loop}s linear infinite}}"
        b = sky(w, 150, 60, 51, [(20, 10, w - 20, 60)]) + R(0, 150, w, 214, INK) + R(0, 142, w, 8, EDGE)
        b += PT(24, 46, title, 20 if w > 700 else 18)
        last_month = None
        for i, week in enumerate(weeks):
            x = x0 + i * cell
            tiles = "".join(R(x, 162 + d["weekday"] * cell, 18, 18, GREENS[tier(d["contributionCount"])]) for d in week)
            b += G("c", tiles, f'style="animation-delay:{(i + 1) / n * loop * .92 - loop:.2f}s"')
            m = int(week[0]["date"][5:7])
            if m != last_month and i < n - 2 and int(week[0]["date"][8:]) <= 7:
                b += T(x, 334, MONTHS[m - 1], 14, SOFT)
            last_month = m
        b += "".join(T(24, 176 + k * cell, c, 14, SOFT) for k, c in ((1, "M"), (3, "W"), (5, "F")))
        b += at(x0 + (n - 1) * cell - 6, 82, sprite("flag", 6)) + at(x0 - 12, 72, G("trek", walker(5)))
        lx = w - 24 - (5 * 26 + 2 * 78)
        b += T(lx, 360, "LESS", 14, SOFT) + "".join(R(lx + 70 + k * 26, 345, 18, 18, g) for k, g in enumerate(GREENS)) + T(lx + 70 + 5 * 26 + 8, 360, "MORE", 14, SOFT)
        save(name, w, 380, css, b.replace(f'<rect x="0" y="150" width="{w}" height="214"', f'<rect x="0" y="150" width="{w}" height="230"'),
             f"Contribution calendar: {total} contributions in the last year")
    draw("map", 1200, weeks, 62, f"WORLD MAP: {total} CONTRIBUTIONS IN THE LAST YEAR")
    draw("map-m", 600, weeks[-25:], 50, "WORLD MAP: LAST 25 WEEKS")


def hud(tiles):
    css = "".join(f".h{i}{{animation:bob 1s steps(2,jump-none) {i * .15:.2f}s infinite}}" for i in range(6))

    def tile(i, w, h):
        icon, label, value, note = tiles[i]
        small = (20, 142) if h > 140 else (34 + len(str(value)) * 36, 108)  # note goes under the number on phones
        return (R(0, 0, w, h, INK) + R(6, 6, w - 12, h - 12, CITY) + at(20, 20, G(f"h{i}", sprite(icon, 4))) + T(70, 46, label, 16, YELLOW)
                + PT(20, 112, value, 36, CREAM, INK, 3) + T(*small, note, 14, SOFT))
    label = "Stats. " + ". ".join(f"{l.capitalize()}: {v} {n.lower()}" for _, l, v, n in tiles)
    save("stats", 1200, 324, css, R(0, 0, 1200, 324, NIGHT) + "".join(at(24 + i % 3 * 389, 24 + i // 3 * 146, tile(i, 374, 130)) for i in range(6)), label)
    save("stats-m", 600, 552, css, R(0, 0, 600, 552, NIGHT) + "".join(at(16 + i % 2 * 292, 20 + i // 2 * 174, tile(i, 276, 164)) for i in range(6)), label)


def towers(months):
    """Contributions per month. Single colour, every tower labelled, all from the same zero line."""
    top = max(v for _, v in months) or 1
    css = "@keyframes up{0%{transform:scaleY(0)}100%{transform:scaleY(1)}}" + "".join(f".t{i}{{transform-origin:0 300px;animation:up .8s steps(8) {i * .1:.1f}s both}}" for i in range(12))

    def draw(name, w, items, x0, step):
        b = R(0, 0, w, 372, NIGHT) + PT(24, 46, "CONTRIBUTIONS PER MONTH", 20)
        for i, (m, v) in enumerate(items):
            x, h = x0 + i * step, round(v / top * 200)
            bricks = "".join(R(x, y, 56, 2, INK, 'fill-opacity=".5"') for y in range(300 - 12, 300 - h, -12))
            b += G(f"t{i}", R(x, 300 - h, 56, h, GREENS[3]) + bricks) + C(x + 28, 290 - h, v, 16) + C(x + 28, 336, MONTHS[int(m[5:]) - 1], 16, SOFT)
        save(name, w, 372, css, b + R(0, 300, w, 6, EDGE), "Contributions per month: " + ", ".join(f"{MONTHS[int(m[5:]) - 1].title()} {v}" for m, v in items))
    draw("months", 1200, months, 44, 96)
    draw("months-m", 600, months[-6:], 34, 94)


def languages(langs):
    css = "@keyframes fill{0%{transform:scaleX(0)}100%{transform:scaleX(1)}}" + "".join(f".l{i}{{transform-origin:var(--o) 0;animation:fill 1s steps(12) {i * .15:.2f}s both}}" for i in range(5))
    label = "Languages in public repos: " + ", ".join(f"{n} {p}%" for n, p in langs)

    def draw(name, w, x, full, title):
        b = R(0, 0, w, 330, NIGHT) + PT(24, 46, title, 20 if w > 700 else 18)
        for i, (n, p) in enumerate(langs):
            y = 82 + i * 46
            b += T(24, y + 21, n.upper(), 16) + R(x, y, full + 8, 28, INK) + R(x + 4, y + 4, round(full * p / 100), 20, CYAN, f'class="l{i}" style="--o:{x + 4}px"')
            b += T(x + full + 22, y + 21, f"{p}%", 16, SOFT)
        save(name, w, 330, css, b, label)
    draw("languages", 1200, 230, 820, "LANGUAGES IN MY PUBLIC REPOS")
    draw("languages-m", 600, 200, 260, "LANGUAGES, PUBLIC REPOS")


def block(text, name, new):
    out, n = re.subn(rf"(<!--{name}-->).*?(<!--/{name}-->)", lambda m: m[1] + new + m[2], text, flags=re.S)
    if n != 1:
        raise SystemExit(f"README marker {name} found {n} times, expected 1")
    return out


def main():
    data = fetch()
    user, now = data["user"], data["user"]["now"]
    weeks = [w["contributionDays"] for w in now["contributionCalendar"]["weeks"]]
    year = [d for w in weeks for d in w]
    total, today = now["contributionCalendar"]["totalContributions"], year[-1]["date"]
    all_days = {d["date"]: d["contributionCount"] for k, v in user.items() if re.fullmatch(r"y\d{4}", k) for w in v["contributionCalendar"]["weeks"] for d in w["contributionDays"]}
    ever = sum(all_days.values())
    longest, current = streaks(all_days, today)
    active = sum(d["contributionCount"] > 0 for d in year[-365:])
    best = max(year, key=lambda d: d["contributionCount"])
    best_day = f"{int(best['date'][8:])} {MONTHS[int(best['date'][5:7]) - 1]}"
    first_year = min(all_days)[:4]

    y, m = int(today[:4]), int(today[5:7])
    keys = [f"{y - (m - 1 - i < 0)}-{(m - 1 - i) % 12 + 1:02d}" for i in range(11, -1, -1)]
    by_month = collections.Counter()
    for d, n in all_days.items():
        by_month[d[:7]] += n
    months = [(k, by_month[k]) for k in keys]

    size = collections.Counter()
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            size[e["node"]["name"]] += e["size"]
    langs = [(n, round(s / sum(size.values()) * 100)) for n, s in size.most_common(5)]

    world_map(weeks, total)
    hud([("star", "12 MONTHS", total, "CONTRIBUTIONS"), ("flame", "STREAK NOW", current, "DAYS"), ("trophy", "BEST STREAK", longest, "DAYS"),
         ("heart", "ACTIVE DAYS", active, "OF 365"), ("coin", "BEST DAY", best["contributionCount"], f"ON {best_day}"), ("clock", "ALL TIME", ever, f"SINCE {first_year}")])
    towers(months)
    languages(langs)

    path = ROOT / "README.md"
    text = path.read_text()
    head = "| " + " | ".join(MONTHS[int(k[5:]) - 1].title() for k, _ in months) + " |"
    table = f"\n\n{head}\n|{' ---: |' * 12}\n| " + " | ".join(str(v) for _, v in months) + " |\n\n"
    table += (f"In the last 12 months, public commits: **{now['totalCommitContributions']}**. Pull requests opened: **{now['totalPullRequestContributions']}**. "
              f"Public repos of my own: **{user['repositories']['totalCount']}**.\n\n")
    text = block(text, "months", table)
    for _, _, n in PULLS:
        state = data[f"p{n}"]["pullRequest"]["state"]
        text = block(text, f"pr{n}", {"OPEN": "in review", "MERGED": "merged", "CLOSED": "closed"}[state])
    path.write_text(text)
    print(f"{total=} {current=} {longest=} {active=} {best_day=} {ever=} {months=} {langs=}")


if __name__ == "__main__":
    main()
