# Awesome Project Management Skills [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of AI agent skills for project managers, program managers, PMO leaders and Scrum Masters.

**What do you need to do today?** [Check a status report](#project-and-pmo-collections) · [Plan a sprint](#agile-and-scrum) · [Update Jira or Smartsheet](#working-in-your-tracker) · [Browse all categories](#contents)

### Try a status check without installing anything

Copy this fictional example into your AI assistant.

```text
Review this update before I send it to the sponsor.

My draft says we're green for a June 12 launch.
The vendor says the test environment will be ready June 11.
Our plan requires three full days of testing once it's ready.
Testing must finish before launch.

Write a two-sentence sponsor update. Explain what puts the date
at risk and ask for one decision. Don't invent a new launch date.
```

**Example sponsor update**

> The June 12 launch is at risk because the test environment arrives June 11 and we need three full days of testing. Should we ask the vendor for earlier access or move the launch?

**Want to save this list?** Sign in to GitHub and click **☆ Star** at the [top of this page](https://github.com/jsconu/awesome-project-management-skills). You can find it again under [Your stars](https://github.com/stars). You can also bookmark this page without an account.

**Know a skill that helps with project work? [Suggest it with a two-question form](https://github.com/jsconu/awesome-project-management-skills/issues/new?template=suggest-a-skill.yml).** You need a free GitHub account, but no Markdown or pull request.

## Contents

- [Getting started](#getting-started)
- [Project and PMO collections](#project-and-pmo-collections)
- [Project management in larger skill libraries](#project-management-in-larger-skill-libraries)
- [Agile and Scrum](#agile-and-scrum)
- [Industry-specific](#industry-specific)
- [Working in your tracker](#working-in-your-tracker)
- [Official connectors](#official-connectors)
- [When coding agents run the project](#when-coding-agents-run-the-project)
- [Certification and study](#certification-and-study)
- [Other languages](#other-languages)
- [Related](#related)

## Getting started

A skill is a set of reusable instructions for a task like reviewing a status report. Pick a task above, open a project and follow its installation guide for your assistant. Many projects store their instructions in a `SKILL.md` file. Read the instructions and any scripts before installing a skill.

- [Agent Skills](https://agentskills.io) - The open format most of these skills follow, with the list of assistants that support it.
- [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) - Anthropic's guide to turning skills on and uploading them.

## Project and PMO collections

Sets of skills for people who run projects, programs and portfolios.

- [AIPM](https://github.com/JeffGeissler/Adaptive-Intelligence-PPM) - Framework for portfolio, program and project management, with skills that help leaders examine evidence and challenge assumptions.
- [Execution Drift Skills](https://github.com/Pulseboard-ai/execution-drift-skills) - Compares what a status report says with Jira, GitHub, Slack and the PRD, and lists each mismatch with its evidence. Written for TPMs and engineering leads.
- [Ondatrace Delivery Agents (shared-folder skill)](https://github.com/jsconu/Ondatrace-Overview/tree/master/ai-skills/shared-memory/ondatrace-shared-memory) - Gives PMOs shared project memory in SharePoint, reconciles status and risks across projects, and builds portfolio views from approved updates.
- [PM Operating Model](https://github.com/Protogrumbles/pm-operating-model) - Skills in four lanes: project (charter, schedule, RAID log, status report), program (RACI, escalation, OKRs), technical program (rollout plans, cutover gates) and portfolio.
- [PMO Assistant](https://github.com/RootCawsLLC/pmo-assistant) - Runs a daily cadence of briefs and end-of-day reports and keeps a ledger of every commitment and open item.
- [PMO Docs](https://github.com/kmutahar/pmo-docs) - Keeps tasks, risks and decisions in YAML files and drafts project documents from them, so the assistant does not make up facts.
- [PMO Platform](https://github.com/cody-hutson/pmo-platform) - Modules for program operations and release management in Claude Code, for senior program managers and PMO directors.
- [PMO Skills (faisal50ai)](https://github.com/faisal50ai/pmo-skills) - Turns project notes into RAID log changes you can review, then writes status reports from the same records.
- [PMO Skills (jsconu)](https://github.com/jsconu/pmo-skills) - Checks to run before a sponsor sees anything, including meeting debriefs, status challenges, date reconciliation, impact tracing and steering prep.
- [Project Manager for Claude Cowork](https://github.com/KirKruglov/claude-project-manager) - Cowork plugin that covers a project from initiation to closure with charters, plans, budgets and risk registers. Based on PMBOK 8 and agile, in English and Russian.

## Project management in larger skill libraries

Big general collections with a section for project work.

- [Claude Skills by alirezarezvani](https://github.com/alirezarezvani/claude-skills/tree/main/project-management) - Project management section with senior PM, Scrum Master, Jira, Confluence and meeting analysis skills.
- [Claude Skills by borghei](https://github.com/borghei/Claude-Skills/tree/main/project-management) - Project management section with program manager, delivery manager, senior PM, Scrum Master and agile coach skills, plus Jira, Linear and Notion skills.
- [Knowledge Work Plugins: Operations](https://github.com/anthropics/knowledge-work-plugins/tree/main/operations) - Anthropic's official operations plugin, with status report, risk assessment, change request and capacity planning skills.
- [PM Skills by mohitagw15856](https://github.com/mohitagw15856/pm-claude-skills) - Large library built mainly for product managers that also covers stakeholder updates and risk registers.

## Agile and Scrum

- [Every Idea (EI Free 2.9.0 beta)](https://github.com/shinchuljin77/every-idea-retrospectives) - Compares two sprints using dated, anonymized notes from the last 28 days and suggests one improvement to test, in English and Korean (submitted by its maintainer, shinchuljin77; custom free-use terms).
- [Jira Board Discovery](https://github.com/ilyaszhunussov/jira-board-discovery) - Interviews a team's manager and recommends a Jira board, statuses and settings.
- [Loremaster](https://github.com/loremaster-ai/loremaster) - Scrum Master and PM skills for Hermes Agent, built around a project wiki that stays the source of truth.
- [One Page Report](https://github.com/saviossouto-claudeai/one-page-report) - Turns a Jira or Azure DevOps CSV export into flow metrics and a probabilistic forecast for a one-page sprint report. In Portuguese and English.
- [Scrum Master Skills](https://github.com/dstevenson1981/scrum-master-skills) - Skills for every Scrum event, SAFe events, impediments, estimation and metrics, plus a class on building your own.
- [Scrum Skills](https://github.com/abrahamFerga/scrum-skills) - Scrum skills that work on your board, such as checking a user story against INVEST in Azure DevOps.
- [scrum-skill (ukkit)](https://github.com/ukkit/scrum-skill) - Turns a PRD or design doc into a Scrum backlog with sprints, story points and dependencies.

## Industry-specific

- [AI-PMO Skills](https://github.com/alexgrebeshok-coder/ai-pmo-skills) - PMO skills for road, bridge and infrastructure construction, including Gantt plans with critical path and progress tracking. Triggers are in Russian.
- [DDC Skills for Construction](https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction) - Skills for construction companies, including schedule management, cost management, procurement and closeout.
- [JGS Systems Engineering Knowledge Packs](https://github.com/jgsystemsconsulting/jgs-se-knowledge-packs) - Knowledge packs built from public sources such as the GAO cost and schedule guides, NASA risk and schedule handbooks and MIL-STD-881 work breakdown structures.
- [Legal Project Management Skills](https://github.com/legalopsconsulting/lpm-skills) - How experienced legal project managers run complex legal matters.
- [Management Consulting Plugin](https://github.com/anotb/management-consulting-plugin) - Skills for a consulting engagement, from structuring the problem through implementation and closeout.
- [Power BI Project Hub](https://github.com/gusbavia/pbi-project-hub) - Builds an Obsidian vault for running Power BI client projects from discovery to sign-off.

## Working in your tracker

Skills that know how to work inside a specific tool.

- [CLI Agent Power Tools for Smartsheet](https://github.com/smartsheet/cli-agent-power-tools) - Smartsheet's own agents for Claude Code and Gemini CLI that find bottlenecks, scan for risk, prep standups and draft updates.
- [Jira Skill](https://github.com/lufox-digital/jira-skill) - Works with Jira issues, worklogs and sprints from Claude Code, on Cloud and on Server or Data Center.
- [Linear Skill](https://github.com/wrsmith108/linear-claude-skill) - Manages Linear issues, projects and teams from Claude Code.

## Official connectors

Many skills need to read your tools. These MCP servers are maintained by the tools' own vendors.

- [Asana](https://developers.asana.com/docs/using-asanas-mcp-server) - Read and update Asana tasks and projects.
- [Atlassian](https://github.com/atlassian/atlassian-mcp-server) - Read and update Jira, Confluence and Jira Service Management.
- [Linear](https://linear.app/docs/mcp) - Read and update Linear issues and projects.
- [monday.com](https://github.com/mondaycom/mcp) - Read and update monday.com boards and items.
- [Notion](https://github.com/makenotion/notion-mcp-server) - Read and update Notion pages and databases.
- [Smartsheet](https://developers.smartsheet.com/ai-mcp/smartsheet/mcp-server) - Read and update Smartsheet sheets.

## When coding agents run the project

For software teams whose AI agents plan and track their own work.

- [AI Release Kit](https://github.com/pmohacks/ai-release-kit) - Moves AI coding tool changes through review, dev, stage and production gates, with Git hooks that block unapproved pushes to live (submitted by its maintainer, PMO Hacks).
- [CCPM](https://github.com/automazeio/ccpm) - Turns PRDs into epics and GitHub issues and runs several agents in parallel, with each change traced back to the spec.
- [PM Pipeline (paulmona)](https://github.com/paulmona/pm) - Takes a product idea through a PRD and technical plan to GitHub milestones and issues, with a cross-linked Notion project board.
- [Project Manager Skill](https://github.com/finna/project-manager-skill) - ChatGPT skill that takes software, app and game projects through milestones, build testing and fix-and-retest loops.
- [scrum-skill (kevanwee)](https://github.com/kevanwee/scrum-skill) - Runs Scrum with AI teammates in Codex and Claude Code, with a human product owner accountable for decisions.

## Certification and study

- [PMP Tutor](https://github.com/pmcoe-ai1/pmp-tutor-skill) - Study companion for the PMP, CAPM, PMI-ACP and PMI-CP exams, from a PMI Authorized Training Partner.

## Other languages

- [ChronoPM](https://github.com/qiusuo0226/chrono-pm-skill) - Chinese. Keeps project facts in Markdown files and asks before important changes take effect.
- [Gestão de Projetos](https://github.com/italoalino/claude-skill-gestao-projetos) - Portuguese and English. A day-to-day project management copilot based on PMBOK 8 and agile practice.
- [PMBOK 6](https://github.com/mb-mal/pmbok6) - Russian. Planning, earned value, PERT, critical path, risk and PMP exam prep.
- [Project Management Guide](https://github.com/genapohub/project-mgmt-guide) - Chinese. Produces charters, WBS, milestone plans, risk registers and communication plans for five common situations.

## Related

- [AI is a Team Sport](https://www.scottgraffius.com/blog/files/successful-ai-teams.html) - Scott M. Graffius explains how technical expertise, communication and teamwork support successful AI projects.
- [Awesome Agent Skills](https://github.com/VoltAgent/claude-code-skills) - Agent skills for every field.
- [Awesome AI Enablement Skills](https://github.com/jsconu/awesome-ai-enablement-skills) - Skills for putting AI to work across an organization.
- [Awesome Claude Skills](https://github.com/ComposioHQ/awesome-claude-skills) - Claude skills for every field.
- [Awesome Customer Experience Skills](https://github.com/jsconu/awesome-customer-experience-skills) - Skills for customer outcomes and service operations.
- [Awesome Legal Skills](https://github.com/lawve-ai/awesome-legal-skills) - Skills for legal work.
- [Awesome PM Skills](https://github.com/menkesu/awesome-pm-skills) - Product management workflows based on Lenny's Podcast.
- [Awesome Process Improvement Skills](https://github.com/jsconu/awesome-process-improvement-skills) - Skills for operational excellence and better workflows.
- [Awesome Project Management](https://github.com/shahedbd/awesome-project-management) - Project management tools and resources.
- [Awesome Workplace Skills](https://github.com/jsconu/awesome-workplace-skills) - Skills for everyday professional work.
- [Beats PM Kit](https://github.com/officebeats/beats-pm-kit) - Skills and agents that act as a second brain for product managers, capturing notes and surfacing follow-ups.
- [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills) - Skills for product managers.

## Contributing

**Did you find something useful?** [Share 30 seconds of feedback](https://docs.google.com/forms/d/e/1FAIpQLSe2jncNAePKjP6USTHAMXmOw1npc4FqrVHAzDYzJNMLroRSrg/viewform?usp=pp_url&entry.729082094=Awesome+Project+Management+Skills) or tell me what resource or project task is missing. No sign-in. Email optional.

Suggestions are welcome. The easiest way is the [suggestion form](https://github.com/jsconu/awesome-project-management-skills/issues/new?template=suggest-a-skill.yml). To open a pull request instead, read the [contribution guidelines](CONTRIBUTING.md) first.

### How entries are reviewed

Each skill is checked for a skill file, installation instructions and recent activity. Official connectors must be maintained by the tool's vendor. A weekly check flags broken links, missing skill files and inactive projects. Inclusion here doesn't imply a security review.

I maintain [PMO Skills](https://github.com/jsconu/pmo-skills) and [Ondatrace Delivery Agents](https://github.com/jsconu/ondatrace-delivery-agents). Both follow the same rules as other entries.

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list.
