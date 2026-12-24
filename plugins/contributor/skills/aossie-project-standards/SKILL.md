---
name: aossie-project-standards
description: Build an AOSSIE project to AOSSIE's project requirements from the first session (branding, README, tests, CI, metadata, releases, security, app stores). Use when starting or scaffolding a project for AOSSIE or one of its Incubator repos, adding a frontend, app, package, server, model, bot or smart contract to an AOSSIE project, setting up its tests, CI, releases or branding, writing its README, or planning a GSoC project.
---

# AOSSIE project standards

The requirements are in
[Info/ProjectRequirements.md](https://github.com/AOSSIE-Org/Info/blob/main/ProjectRequirements.md),
each with an ID, a stage (Start, Release, Launch) and a "Mature only" mark. That page decides *what* is
required; the references here explain *how*. Read it first (raw:
https://raw.githubusercontent.com/AOSSIE-Org/Info/main/ProjectRequirements.md). If you cannot reach
it, use the references and tell the contributor that you could not check the current list.

## 1. Know the project

- **Type(s):** web frontend, blockchain frontend, smart contracts, mobile, desktop, library, server,
  peer-to-peer node, language model, bot. A project can have several.
- **Status:** *incubating* if it lives in `projects/<user>/<project>/` of an `Incubator-*` repo,
  otherwise *mature*. For an incubating project, skip "Mature only" items and touch nothing outside
  its folder. "Project root" below means that folder.

Look at the files before asking. Ask only what you cannot tell.

## 2. Load only the references you need

| Always | [repo.md](references/repo.md), [branding.md](references/branding.md), [testing-and-quality.md](references/testing-and-quality.md) |
|---|---|
| Web frontend or landing page | [web.md](references/web.md) |
| Mobile or desktop app | [apps.md](references/apps.md) |
| Server or peer-to-peer node | [servers-and-p2p.md](references/servers-and-p2p.md) |
| Library or package | [libraries.md](references/libraries.md) |
| Language model or bot | [llms-and-bots.md](references/llms-and-bots.md) |
| Smart contracts or their frontend | [web3.md](references/web3.md) |

For design choices (storage, backends, API keys), also use the `aossie-architecture` skill.

## 3. Start items are part of the first work

- When you scaffold a project, include the Start items in the plan and the first commits: tests with
  their command, configuration separate from code, real README text, metadata, the `brand/` folder.
- When you add to an existing project, meet the requirements for what you add. Mention other gaps
  briefly; do not fix them in the same PR unless the contributor wants that.
- Never leave template `TODO`s behind for things you know. For things you don't know, ask.

## 4. Design for the Release items

They are checked later but decided now. Keep logic testable without the UI, network or clock; keep
values someone may want to change in configuration; fix warnings when they appear; write tests with
each feature rather than at the end. A codebase built this way reaches 90% coverage; one that was
not has to be rewritten to get there.

## 5. Leave to people what only people can do

Say clearly what you need, and never fake it with placeholders that look finished:

- choosing the logo and approving the brand;
- accounts for app stores, npm, Hugging Face, Ollama and YouTube, and `<project>.aossie.org`
  addresses: the contributor asks AOSSIE's admins on Discord, early;
- signing `CAA.md`, listing maintainers, and certifying their own knowledge in
  `BestPracticesChecklist.md`;
- peer audits, screenshots and videos of the real project, posts and messages.

## 6. Keep the status visible

Create `ProjectStatus.md` in the project root with the `aossie-project-check` skill once the first
version works, and update it after each significant piece of work. Before the contributor calls the
project finished, run the full check.
