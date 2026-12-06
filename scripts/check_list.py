#!/usr/bin/env python3
"""Check the list in README.md.

It checks the format of every entry, alphabetical order and duplicates, then
tests each link. For GitHub links it also flags repositories that are missing,
archived, moved or not updated in the last 12 months.

Usage:
  python3 scripts/check_list.py                       check everything
  python3 scripts/check_list.py --report report.md    also write the report to a file
  python3 scripts/check_list.py --changed-from REF    check format, plus only the links added since REF

Set GITHUB_TOKEN to avoid GitHub's low rate limit for anonymous requests.

Exit codes: 0 when nothing needs fixing, 10 when something does.
Any other code means the check itself failed.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

PROBLEMS_FOUND = 10
STALE_DAYS = 365
SKIP_SECTIONS = {"Contents", "Contributing", "License"}
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
GITHUB = re.compile(
    r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/#?]+?)(?:\.git)?"
    r"(?:/tree/(?P<ref>[^/]+)(?:/(?P<path>[^#?]+?))?)?/?(?:[#?].*)?$"
)
USER_AGENT = "awesome-project-management-skills-check"


def parse(text):
    """Return the entries and any format problems."""
    entries, problems = [], []
    section = None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if section is None or section in SKIP_SECTIONS or not line.startswith("- "):
            continue
        match = ENTRY.match(line)
        if not match:
            problems.append(
                f"Line {number} ({section}): the entry should look like "
                "`- [Name](https://link) - What it does, in one sentence.`"
            )
            continue
        description = match["desc"]
        if not description[0].isupper():
            problems.append(f"Line {number} ({section}): the description should start with a capital letter.")
        if not description.endswith("."):
            problems.append(f"Line {number} ({section}): the description should end with a period.")
        entries.append({"line": number, "section": section, "name": match["name"], "url": match["url"]})

    previous = {}
    for entry in entries:
        before = previous.get(entry["section"])
        if before and entry["name"].lower() < before["name"].lower():
            problems.append(
                f"Line {entry['line']} ({entry['section']}): \"{entry['name']}\" should come before "
                f"\"{before['name']}\" to keep the section in alphabetical order."
            )
        previous[entry["section"]] = entry

    seen = {}
    for entry in entries:
        key = entry["url"].rstrip("/").lower()
        if key in seen:
            problems.append(f"Line {entry['line']}: {entry['url']} is already listed on line {seen[key]}.")
        else:
            seen[key] = entry["line"]
    return entries, problems


def request(url, token=None):
    headers = {"User-Agent": USER_AGENT}
    if token:
        headers["Authorization"] = f"Bearer {token}"
        headers["Accept"] = "application/vnd.github+json"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as response:
        return response.status, response.read()


def request_with_retry(url, token=None):
    """Return (status, body). Network errors are retried once, then returned as status None."""
    last_error = None
    for _ in range(2):
        try:
            return request(url, token)
        except urllib.error.HTTPError as error:
            return error.code, b""
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            last_error = error
    return None, str(last_error).encode()


def check_github(entry, match, token, today):
    """Return (problems, warnings) for a GitHub link."""
    owner, repo = match["owner"], match["repo"]
    status, body = request_with_retry(f"https://api.github.com/repos/{owner}/{repo}", token)
    if status == 404:
        return [f"the repository {owner}/{repo} no longer exists or is private."], []
    if status != 200:
        return [], [f"GitHub didn't answer for {owner}/{repo} (status {status}). Check it by hand."]

    data = json.loads(body)
    problems = []
    if data.get("full_name", "").lower() != f"{owner}/{repo}".lower():
        problems.append(f"the repository moved to {data['full_name']}. Update the link.")
    if data.get("archived"):
        problems.append("the repository is archived. Remove the entry.")
    pushed = data.get("pushed_at")
    if pushed:
        pushed_on = datetime.datetime.strptime(pushed[:10], "%Y-%m-%d").date()
        if (today - pushed_on).days > STALE_DAYS:
            problems.append(
                f"last updated on {pushed_on}, more than 12 months ago. Remove the entry, "
                "or keep it and note why it's still useful."
            )

    if match["path"]:
        ref = urllib.parse.quote(match["ref"], safe="")
        path = urllib.parse.quote(match["path"])
        status, _ = request_with_retry(
            f"https://api.github.com/repos/{data['full_name']}/contents/{path}?ref={ref}", token
        )
        if status == 404:
            problems.append(f"the folder {match['path']} no longer exists in the repository.")
    return problems, []


def check_web(entry):
    """Return (problems, warnings) for any other link."""
    status, body = request_with_retry(entry["url"])
    if status is None:
        return [f"the link could not be reached ({body.decode(errors='replace')})."], []
    if status in (401, 403, 429):
        return [], [f"the site refused the automated check (status {status}). Check it by hand."]
    if status >= 400:
        return [f"the link returns an error (status {status})."], []
    return [], []


def check_link(entry, token, today):
    match = GITHUB.match(entry["url"])
    try:
        if match:
            return check_github(entry, match, token, today)
        return check_web(entry)
    except Exception as error:  # one bad link shouldn't stop the whole check
        return [], [f"the check failed on this link ({error}). Check it by hand."]


def added_urls(base_ref, readme):
    diff = subprocess.run(
        ["git", "diff", "--unified=0", f"{base_ref}...HEAD", "--", readme],
        check=True, capture_output=True, text=True,
    ).stdout
    urls = set()
    for line in diff.splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            match = ENTRY.match(line[1:])
            if match:
                urls.add(match["url"])
    return urls


def describe(entry):
    return f"Line {entry['line']} ({entry['section']}): [{entry['name']}]({entry['url']})"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--readme", default="README.md")
    parser.add_argument("--report", help="also write the report to this file")
    parser.add_argument("--changed-from", help="only test links added since this git ref")
    args = parser.parse_args()

    with open(args.readme, encoding="utf-8") as handle:
        entries, problems = parse(handle.read())

    to_check = entries
    if args.changed_from:
        urls = added_urls(args.changed_from, args.readme)
        to_check = [entry for entry in entries if entry["url"] in urls]

    token = os.environ.get("GITHUB_TOKEN")
    today = datetime.date.today()
    warnings = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda entry: check_link(entry, token, today), to_check))
    for entry, (link_problems, link_warnings) in zip(to_check, results):
        problems += [f"{describe(entry)}: {text}" for text in link_problems]
        warnings += [f"{describe(entry)}: {text}" for text in link_warnings]

    count = len(to_check)
    scope = f"{count} new link{'' if count == 1 else 's'}" if args.changed_from else f"{len(entries)} entries"
    lines = [f"Checked the format of {len(entries)} entries and tested {scope} on {today}.", ""]
    if problems:
        lines += ["## Needs fixing", ""] + [f"- [ ] {text}" for text in problems] + [""]
    if warnings:
        lines += ["## Check by hand", ""] + [f"- [ ] {text}" for text in warnings] + [""]
    if not problems and not warnings:
        lines.append("Nothing needs fixing.")
    report = "\n".join(lines).rstrip() + "\n"

    print(report)
    if args.report:
        with open(args.report, "w", encoding="utf-8") as handle:
            handle.write(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(report)
    return PROBLEMS_FOUND if problems else 0


if __name__ == "__main__":
    sys.exit(main())
