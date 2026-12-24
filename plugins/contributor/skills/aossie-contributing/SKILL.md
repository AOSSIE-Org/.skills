---
name: aossie-contributing
description: How to contribute to an AOSSIE (AOSSIE-Org) repository with an AI agent, following AOSSIE's AI usage policy, contribution rules and communication rules. Use when a contributor starts working on an AOSSIE repo, asks how to start, picks an issue, or asks you to write an issue, a PR description or a Discord message for an AOSSIE project.
---

# Contributing to AOSSIE

AOSSIE's rules live in https://github.com/AOSSIE-Org/Info. The ones that matter while you
help a contributor are summarised here; read the linked files when in doubt.

## 1. Before writing code

1. Read the repo's `AGENTS.md` (or `CLAUDE.md`), `README.md` and `CONTRIBUTING.md`. If the repo
   has no `CONTRIBUTING.md`, the org default applies:
   https://github.com/AOSSIE-Org/Info/blob/main/CONTRIBUTING.md
2. Check the project's own AI policy (`AI-UsagePolicy.md`), if it exists. It overrides the general
   one (https://github.com/AOSSIE-Org/Info/blob/main/CONTRIBUTING.md#using-ai).
3. Find the issue the work belongs to. For large changes the contributor should open an issue and
   be assigned first (or, if nobody has been active on it for 2+ days, say so on the issue and
   start). Small fixes can go straight to a PR. Search open issues and PRs first: duplicates
   are not acceptable.
4. Make sure the project builds and runs locally before changing it. If setup fails, help fix
   the setup; do not start coding on a broken environment.

5. For a new project, or a large addition to one, use the `aossie-project-standards` skill before
   planning. New projects usually go to an incubator repo:
   https://github.com/AOSSIE-Org/Info/blob/main/CONTRIBUTING.md#incubation

## 2. What you must not do for the contributor

- Do not scan the codebase and mass-produce issues or PRs. Every issue must describe a problem
  the contributor has confirmed themselves (reproduction steps, logs or screenshots).
- Do not present AI-generated ideas as the contributor's own. In proposals (e.g. GSoC) and
  Discord messages, say which parts came from AI.
- Do not add frameworks, change state management, restructure folders or add backends without
  the maintainers agreeing on Discord first (see `aossie-architecture`).
- Do not open a PR with code the contributor has not run and tested locally.

## 3. Writing the PR

Use the repo's PR template (`.github/PULL_REQUEST_TEMPLATE.md`, or the org default). PRs whose
description does not follow the template may be closed without review. Fill every section:

- the issue it addresses (`Fixes #n`),
- what changed and how to test it,
- screenshots or recordings for any UI change,
- **AI usage**: which models or tools were used, for what, and how the result was verified. This is
  mandatory whenever AI helped, and you are an AI, so it always applies to PRs you help write.

Good PR titles state the change: `fix: navigation crash when the email field is empty`.

## 4. After opening the PR

- CodeRabbit reviews every PR. All its comments must be addressed or answered before asking a
  human to review (see `aossie-coderabbit`).
- Tell the maintainers on Discord (AOSSIE Discord, in the project's channel; ask in a general
  channel if the project has none). Draft for the contributor:
  ```
  I have opened PR #<n> for issue #<m> in <repo>: <url>
  It <one-line summary>. Ready for review once CodeRabbit's comments are resolved.
  ```
- Communication is public: no DMs to mentors, especially from GSoC candidates.

## 5. Before calling a project finished

Run the `aossie-project-check` skill and tell the contributor honestly what is still missing. A peer
audit (`aossie-peer-audit`) and a security review (`security-review`, `security-remediation`) come
before a release, and `aossie-launch` after it.

## 6. Tone

Mentors are volunteers. Help the contributor write short, specific, polite messages. Never
generate long AI-sounding messages, because AI slop in issues, PRs or Discord can get contributors banned.
