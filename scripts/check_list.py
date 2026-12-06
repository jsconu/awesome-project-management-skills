#!/usr/bin/env python3
"""Check the list in README.md.

It checks the format of every entry, alphabetical order and duplicates, then
tests each link. For GitHub links it also checks the linked folder or file, and
that a skill entry still has a SKILL.md where it points.

Results come in three groups:
  Needs fixing     broken or moved links, missing folders, format problems
  For your review  archived repositories, no updates in 12 months, no SKILL.md
                   at the linked location. Nothing is removed automatically.
  Check by hand    sites that refused the automated check

Entries listed in scripts/reviewed.txt were reviewed and kept on purpose: they
are not flagged for review again, but their links are still tested.

Usage:
  python3 scripts/check_list.py                       check everything
  python3 scripts/check_list.py --report report.md    also write the report to a file
  python3 scripts/check_list.py --changed-from REF    check format, plus only the links added since REF

Set GITHUB_TOKEN to avoid GitHub's low rate limit for anonymous requests.

Exit codes: 0 when nothing needs attention, 10 when something does (in
--changed-from mode, only "Needs fixing" counts). Any other code means the
check itself failed.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

NEEDS_ATTENTION = 10
STALE_DAYS = 365
SKIP_SECTIONS = {"Contents", "Contributing", "License"}
# Sections whose entries are not skills, so the SKILL.md check doesn't apply.
NOT_SKILLS = {"Getting started", "Official connectors", "Related"}
ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\) - (?P<desc>.+)$")
GITHUB = re.compile(
    r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/#?]+?)(?:\.git)?"
    r"(?:/(?:tree|blob)/(?P<ref>[^/]+)(?:/(?P<path>[^#?]+?))?)?/?(?:[#?].*)?$"
)
USER_AGENT = "awesome-project-management-skills-check"
RETRY_STATUSES = {429, 500, 502, 503, 504}
RETRY_WAITS = (2, 6)  # seconds before the second and third attempts
HERE = os.path.dirname(os.path.abspath(__file__))


def normalize(url):
    return url.rstrip("/").lower()


def load_reviewed(path):
    reviewed = set()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                link = line.split("#", 1)[0].strip()
                if link:
                    reviewed.add(normalize(link))
    return reviewed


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
        key = normalize(entry["url"])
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
    """Return (status, body). Temporary failures are retried twice.

    A network failure that persists comes back as status None with the error as the body.
    """
    status, body = None, b""
    for attempt in range(len(RETRY_WAITS) + 1):
        if attempt:
            time.sleep(RETRY_WAITS[attempt - 1])
        try:
            return request(url, token)
        except urllib.error.HTTPError as error:
            status, body = error.code, b""
            if status not in RETRY_STATUSES:
                return status, body
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            status, body = None, str(error).encode()
    return status, body


def repo_paths(full_name, ref, token):
    """Every file and folder path in the repository at ref, or None if GitHub can't list them all."""
    status, body = request_with_retry(
        f"https://api.github.com/repos/{full_name}/git/trees/{urllib.parse.quote(ref, safe='')}?recursive=1", token
    )
    if status != 200:
        return None
    data = json.loads(body)
    if data.get("truncated"):
        return None
    return [item["path"] for item in data.get("tree", [])]


def check_github(entry, match, token, today, reviewed):
    """Return (problems, review, warnings) for a GitHub link."""
    owner, repo = match["owner"], match["repo"]
    status, body = request_with_retry(f"https://api.github.com/repos/{owner}/{repo}", token)
    if status == 404:
        return [f"the repository {owner}/{repo} no longer exists or is private."], [], []
    if status != 200:
        return [], [], [f"GitHub didn't answer for {owner}/{repo} (status {status}). Check it by hand."]

    data = json.loads(body)
    full_name = data["full_name"]
    problems, review = [], []
    if full_name.lower() != f"{owner}/{repo}".lower():
        problems.append(f"the repository moved to {full_name}. Update the link.")

    ref = match["ref"] or data.get("default_branch", "main")
    path = urllib.parse.unquote(match["path"]) if match["path"] else None
    paths = repo_paths(full_name, ref, token)

    if path:
        if paths is not None:
            exists = any(p == path or p.startswith(path + "/") for p in paths)
        else:
            status, _ = request_with_retry(
                f"https://api.github.com/repos/{full_name}/contents/{urllib.parse.quote(path)}"
                f"?ref={urllib.parse.quote(ref, safe='')}",
                token,
            )
            exists = status != 404
        if not exists:
            problems.append(f"{path} no longer exists in the repository. The skill may have moved.")

    is_reviewed = normalize(entry["url"]) in reviewed
    if not is_reviewed:
        if data.get("archived"):
            review.append("the repository is archived. Decide whether the entry should stay.")
        pushed = data.get("pushed_at")
        if pushed:
            pushed_on = datetime.date.fromisoformat(pushed[:10])
            if (today - pushed_on).days > STALE_DAYS:
                review.append(f"no updates since {pushed_on}, more than 12 months ago. Decide whether it's still useful.")
        if entry["section"] not in NOT_SKILLS and paths is not None and not problems:
            prefix = path or ""
            has_skill = any(
                p.endswith("SKILL.md") and (not prefix or p == prefix or p.startswith(prefix + "/"))
                for p in paths
            )
            if not has_skill:
                review.append(
                    "no SKILL.md at the linked location. Check that the skill hasn't moved or changed format."
                )
    return problems, review, []


def check_web(entry):
    """Return (problems, review, warnings) for any other link."""
    status, body = request_with_retry(entry["url"])
    if status is None:
        return [f"the link could not be reached ({body.decode(errors='replace')})."], [], []
    if status in (401, 403, 429):
        return [], [], [f"the site refused the automated check (status {status}). Check it by hand."]
    if status >= 400:
        return [f"the link returns an error (status {status})."], [], []
    return [], [], []


def check_link(entry, token, today, reviewed):
    match = GITHUB.match(entry["url"])
    try:
        if match:
            return check_github(entry, match, token, today, reviewed)
        return check_web(entry)
    except Exception as error:  # one bad link shouldn't stop the whole check
        return [], [], [f"the check failed on this link ({error}). Check it by hand."]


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
    parser.add_argument("--reviewed", default=os.path.join(HERE, "reviewed.txt"))
    parser.add_argument("--report", help="also write the report to this file")
    parser.add_argument("--changed-from", help="only test links added since this git ref")
    args = parser.parse_args()

    with open(args.readme, encoding="utf-8") as handle:
        entries, problems = parse(handle.read())
    reviewed = load_reviewed(args.reviewed)

    to_check = entries
    if args.changed_from:
        urls = added_urls(args.changed_from, args.readme)
        to_check = [entry for entry in entries if entry["url"] in urls]

    token = os.environ.get("GITHUB_TOKEN")
    today = datetime.date.today()
    review, warnings = [], []
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda entry: check_link(entry, token, today, reviewed), to_check))
    for entry, (link_problems, link_review, link_warnings) in zip(to_check, results):
        problems += [f"{describe(entry)}: {text}" for text in link_problems]
        review += [f"{describe(entry)}: {text}" for text in link_review]
        warnings += [f"{describe(entry)}: {text}" for text in link_warnings]

    count = len(to_check)
    scope = f"{count} new link{'' if count == 1 else 's'}" if args.changed_from else f"{len(entries)} entries"
    lines = [f"Checked the format of {len(entries)} entries and tested {scope} on {today}.", ""]
    if problems:
        lines += ["## Needs fixing", ""] + [f"- [ ] {text}" for text in problems] + [""]
    if review:
        lines += ["## For your review", ""] + [f"- [ ] {text}" for text in review] + [""]
    if warnings:
        lines += ["## Check by hand", ""] + [f"- [ ] {text}" for text in warnings] + [""]
    if problems or review:
        lines += [
            "Nothing is removed automatically. For review items, either remove the entry or keep it "
            "by adding its link and a short reason to `scripts/reviewed.txt`.",
            "",
        ]
    if not problems and not review and not warnings:
        lines.append("Nothing needs attention.")
    report = "\n".join(lines).rstrip() + "\n"

    print(report)
    if args.report:
        with open(args.report, "w", encoding="utf-8") as handle:
            handle.write(report)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(report)

    needs_attention = problems if args.changed_from else problems or review
    return NEEDS_ATTENTION if needs_attention else 0


if __name__ == "__main__":
    sys.exit(main())
