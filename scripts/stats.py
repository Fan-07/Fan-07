"""Builds stats + streak cards from the GitHub GraphQL API. Needs GH_TOKEN (or `gh auth token`)."""
import json, os, subprocess, sys, urllib.request
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from theme import THEMES, svg, esc

OUT = Path(__file__).resolve().parent.parent / "assets"
USER = os.environ.get("GH_USER", "Fan-07")


def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    return t or subprocess.check_output(["gh", "auth", "token"], text=True).strip()


def gql(q, **v):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": q, "variables": v}).encode(),
        headers={"Authorization": f"bearer {token()}", "User-Agent": "profile-cards"},
    )
    r = json.load(urllib.request.urlopen(req))
    if "errors" in r:
        sys.exit(r["errors"])
    return r["data"]["user"]


def collect():
    base = gql("""query($u:String!){user(login:$u){createdAt followers{totalCount}
      repositories(ownerAffiliations:OWNER,isFork:false,first:100,privacy:PUBLIC){totalCount nodes{stargazerCount}}
      pullRequests{totalCount}}}""", u=USER)
    created = datetime.fromisoformat(base["createdAt"].replace("Z", "+00:00"))
    days, commits, y = {}, 0, created.year
    while y <= date.today().year:
        a = max(created, datetime(y, 1, 1, tzinfo=timezone.utc)).isoformat()
        b = min(datetime.now(timezone.utc), datetime(y, 12, 31, 23, 59, 59, tzinfo=timezone.utc)).isoformat()
        u = gql("""query($u:String!,$a:DateTime!,$b:DateTime!){user(login:$u){contributionsCollection(from:$a,to:$b){
          totalCommitContributions contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}""", u=USER, a=a, b=b)
        cc = u["contributionsCollection"]
        commits += cc["totalCommitContributions"]
        for w in cc["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                days[d["date"]] = d["contributionCount"]
        y += 1
    stars = sum(n["stargazerCount"] for n in base["repositories"]["nodes"])
    # streaks
    today = date.today()
    cur = 0
    d = today if days.get(today.isoformat(), 0) else today - timedelta(days=1)  # today may not have happened yet
    while days.get(d.isoformat(), 0):
        cur += 1
        d -= timedelta(days=1)
    best = run = 0
    for k in sorted(days):
        run = run + 1 if days[k] else 0
        best = max(best, run)
    return dict(commits=commits, repos=base["repositories"]["totalCount"], stars=stars,
                prs=base["pullRequests"]["totalCount"], followers=base["followers"]["totalCount"],
                total=sum(days.values()), cur=cur, best=best)


def tiles(items, title, t, h):
    c = THEMES[t]
    body = f'<text class="up" x="48" y="64" font-size="14" letter-spacing="3" fill="{c["accent"]}" font-weight="700">{title}</text>'
    n = len(items)
    colw = (840 - 96) / n
    for i, (num, lab) in enumerate(items):
        x = 48 + colw * i
        body += (
            f'<text class="up" x="{x}" y="{h - 78}" font-size="58" font-weight="800" fill="{c["fg"]}" style="animation-delay:{.1 * i:.1f}s">{esc(num)}</text>'
            f'<text class="fade" x="{x + 2}" y="{h - 42}" font-size="18" fill="{c["mute"]}">{esc(lab)}</text>'
        )
    return svg(840, h, title.lower(), body, t)


if __name__ == "__main__":
    s = collect()
    print(s)
    for t in THEMES:
        (OUT / f"stats-{t}.svg").write_text(tiles(
            [(s["commits"], "commits"), (s["prs"], "pull requests"), (s["stars"], "stars"), (s["repos"], "public repos")], "GITHUB", t, 220))
        (OUT / f"streak-{t}.svg").write_text(tiles(
            [(s["cur"], "current streak (days)"), (s["best"], "longest streak (days)"), (s["total"], "total contributions")], "STREAK", t, 220))
