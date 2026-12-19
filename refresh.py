"""Update the profile using public GitHub data. Run via the profile workflow."""

import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

QUERY = """
{
  user(login: "iu0302") {
    repositories(privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) { totalCount }
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date weekday contributionCount contributionLevel } }
      }
    }
  }
  prs: search(query: "is:public is:pr author:iu0302 -user:iu0302 sort:updated-desc", type: ISSUE, first: 5) {
    issueCount
    nodes { ... on PullRequest { url number state updatedAt repository { nameWithOwner } } }
  }
  project: repository(owner: "iu0302", name: "rag-rank-diff") { ...Project }
  knowcheck: repository(owner: "iu0302", name: "knowcheck") { ...Project }
}
fragment Project on Repository {
    name
    isPrivate
    latestRelease { url publishedAt tagName }
    defaultBranchRef { target { ... on Commit {
      history(first: 3) { nodes { url committedDate abbreviatedOid messageHeadline } }
    } } }
}
"""


def get_data():
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY}).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "User-Agent": "iu0302-profile",
            "Content-Type": "application/json",
        },
    )
    with urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    return result["data"]


def calendar(data):
    user = data["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    levels = dict(
        zip(
            [
                "NONE",
                "FIRST_QUARTILE",
                "SECOND_QUARTILE",
                "THIRD_QUARTILE",
                "FOURTH_QUARTILE",
            ],
            ["#233546", "#145e62", "#168a83", "#2cc39c", "#80f5cb"],
            strict=True,
        )
    )
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="920" height="210" viewBox="0 0 920 210">',
        '<rect width="920" height="210" rx="16" fill="#0e1d2b"/>',
        '<g font-family="monospace" font-size="16" fill="#c6d9e3">',
    ]
    for x, value, label in [
        (36, cal["totalContributions"], "contributions / year"),
        (400, user["repositories"]["totalCount"], "original public repos"),
        (720, data["prs"]["issueCount"], "external PRs"),
    ]:
        out.append(
            f'<text x="{x}" y="39"><tspan font-size="24" fill="#80f5cb">{value}</tspan> {label}</text>'
        )
    for col, week in enumerate(cal["weeks"]):
        x = 36 + col * 16
        for day in week["contributionDays"]:
            date = day["date"]
            if date.endswith("-01") and col < 52:
                out.append(f'<text x="{x}" y="73" font-size="13">{date[5:7]}</text>')
            y = 84 + day["weekday"] * 16
            color = levels[day["contributionLevel"]]
            out.append(
                f'<rect x="{x}" y="{y}" rx="3" width="13" height="13" fill="{color}">'
                f"<title>{date} · {day['contributionCount']}</title></rect>"
            )
    out.append("</g></svg>")
    svg = "\n".join(out) + "\n"
    ElementTree.fromstring(svg)
    return svg


def label(text):
    return "".join(
        c if c.isalnum() or c in " ._-" else f"&#{ord(c)};" for c in text[:90]
    )


def activity(data):
    rows = []
    states = {"OPEN": "待审", "MERGED": "已合并", "CLOSED": "已关闭"}
    for pr in data["prs"]["nodes"]:
        name = pr["repository"]["nameWithOwner"]
        rows.append(
            (
                pr["updatedAt"],
                f"外部 PR · [{name} #{pr['number']}]({pr['url']}) · {states[pr['state']]}",
            )
        )
    recent_prs = sorted(rows, reverse=True)[:2]
    rows = []
    for key in ("project", "knowcheck"):
        project = data.get(key)
        if not project or project["isPrivate"] or not project["defaultBranchRef"]:
            continue
        release = project["latestRelease"]
        if release:
            rows.append(
                (
                    release["publishedAt"],
                    f"发布 · [{project['name']} {label(release['tagName'])}]({release['url']})",
                )
            )
        for commit in project["defaultBranchRef"]["target"]["history"]["nodes"]:
            rows.append(
                (
                    commit["committedDate"],
                    f"[{project['name']} {commit['abbreviatedOid']}]({commit['url']}) · {label(commit['messageHeadline'])}",
                )
            )
    return "\n".join(
        f"- {date[:10]}　{line}" for date, line in sorted(recent_prs + sorted(rows, reverse=True)[:6], reverse=True)
    )


def main():
    data = get_data()
    path = Path("README.md")
    start, end = "<!-- activity -->", "<!-- /activity -->"
    prefix, block = path.read_text(encoding="utf-8").split(start)
    _, suffix = block.split(end)
    readme = f"{prefix}{start}\n{activity(data)}\n{end}{suffix}"
    Path("calendar.svg").write_text(calendar(data), encoding="utf-8")
    path.write_text(readme, encoding="utf-8")


if __name__ == "__main__":
    main()
