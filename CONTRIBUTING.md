# Contributing

Thanks for suggesting a skill. There are two ways to do it:

- **The easy way:** fill in the [suggestion form](https://github.com/jsconu/awesome-project-management-skills/issues/new?template=suggest-a-skill.yml). You don't need to edit any files.
- **A pull request:** add one line to `README.md`, following the rules below. A check runs on your pull request to test the format and your link.

## What gets in

- It is for people who run projects, programs, portfolios or agile teams. Skills for coding agents that plan their own work go in their own section.
- It has at least one skill file (`SKILL.md` or the equivalent for its assistant). A list of prompts, or a plan to build skills later, doesn't count yet.
- Its README says what it does and how to install it.
- It was updated in the last 12 months.
- Connectors are listed only when the tool's own vendor maintains them.
- Your own project is welcome. Say so in the pull request.

## How to add an entry

- Add one line to the right section, in alphabetical order:

  ```markdown
  - [Name](https://link) - What it does, in one sentence.
  ```

- Start the description with a capital letter and end it with a period.
- Say what it does, not how good it is. Leave out words like "best", "powerful" and "ultimate".
- If the skills aren't in English, add it under Other languages and start the description with the language.
- One entry per pull request makes review faster.

## Changes and removals

An entry is removed when it stops meeting these rules, for example when the repository is archived or deleted, or has had no updates for 12 months. A weekly check tests every link and lists anything that needs attention in an issue called "Weekly list check". If you maintain an entry and want it changed or removed, open an issue.

To run the same check yourself: `python3 scripts/check_list.py`. It needs only Python. Set `GITHUB_TOKEN` to avoid GitHub's rate limit.
