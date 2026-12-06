# Contributing

Thanks for suggesting a skill. There are two ways to do it:

- **The easy way:** fill in the [suggestion form](https://github.com/jsconu/awesome-project-management-skills/issues/new?template=suggest-a-skill.yml). Only two questions are required: a direct link to the skill and the project-management task it helps with.
- **A pull request:** add one line to `README.md`, following the rules below. A check runs on your pull request to test the format and your link.

## What gets in

- It is for people who run projects, programs, portfolios or agile teams. Skills for coding agents that plan their own work go in their own section.
- **Skills** need at least one skill file (`SKILL.md` or the equivalent for its assistant). A list of prompts, or a plan to build skills later, doesn't count yet.
- **Official connectors** have their own rule: the tool's own vendor maintains them and publishes setup instructions. They don't need a skill file.
- Its README or docs say what it does and how to install it.
- It is actively maintained when you suggest it. Usually that means an update in the last 12 months.
- Your own project is welcome. Say so in the pull request or the form, and the list will note it.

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

A weekly check tests every link and skill location. It keeps one issue called "Weekly list check" open while something needs attention and closes it when nothing does.

- **Fixed:** broken links, moved repositories and skill folders that no longer exist.
- **Reviewed:** archived repositories, entries with no updates for 12 months, and links with no `SKILL.md`. Twelve months without updates is a prompt to take a look, not an automatic cutoff. A skill that still works and is still useful can stay, with its link and a short reason added to `scripts/reviewed.txt`.
- **Nothing is removed automatically.** The maintainer decides.

If you maintain an entry and want it changed or removed, open an issue.

To run the same check yourself: `python3 scripts/check_list.py`. It needs only Python. Set `GITHUB_TOKEN` to avoid GitHub's rate limit.
