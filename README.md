# AOSSIE Agent Skills

Shared [Agent Skills](https://agentskills.io) for people working on [AOSSIE](https://aossie.org)
projects with AI coding agents. Each skill is a folder with a `SKILL.md` that tells the agent how to
do one job the AOSSIE way.

The skills are grouped into three plugins, by who uses them:

### `contributor`: anyone contributing to an AOSSIE repo

| Skill | Use it for |
|---|---|
| [`aossie-contributing`](plugins/contributor/skills/aossie-contributing/SKILL.md) | Starting work on a repo, issues, PR descriptions with AI disclosure, Discord messages |
| [`aossie-architecture`](plugins/contributor/skills/aossie-architecture/SKILL.md) | Design decisions: "sunny" local-first apps, bring-your-own-key, stack standards |
| [`aossie-project-standards`](plugins/contributor/skills/aossie-project-standards/SKILL.md) | Building to AOSSIE's [project requirements](https://github.com/AOSSIE-Org/Info/blob/main/ProjectRequirements.md) from the first session |
| [`aossie-project-check`](plugins/contributor/skills/aossie-project-check/SKILL.md) | Seeing what is met and what is missing, with evidence, and updating `ProjectStatus.md` |
| [`aossie-coderabbit`](plugins/contributor/skills/aossie-coderabbit/SKILL.md) | Working through CodeRabbit review comments before asking for human review |
| [`security-review`](plugins/contributor/skills/security-review/SKILL.md) | Security review of contracts, frontends, backends and mobile apps |
| [`security-remediation`](plugins/contributor/skills/security-remediation/SKILL.md) | Closing out a security review after fixes |
| [`aossie-peer-audit`](plugins/contributor/skills/aossie-peer-audit/SKILL.md) | Auditing a peer's project, or answering an audit of yours |
| [`aossie-launch`](plugins/contributor/skills/aossie-launch/SKILL.md) | Planning a launch and drafting announcements that you edit and post |
| [`gsoc-final-report`](plugins/contributor/skills/gsoc-final-report/SKILL.md) | Building a GSoC final report from your PRs and issues |

### `maintainer`: maintainers, mentors and triageurs

| Skill | Use it for |
|---|---|
| [`aossie-triage`](plugins/maintainer/skills/aossie-triage/SKILL.md) | Triaging open PRs and issues by AOSSIE's triage rules |
| [`aossie-untrusted-content`](plugins/maintainer/skills/aossie-untrusted-content/SKILL.md) | Reviewing contributor code and text safely (prompt injection, malicious build scripts) |
| [`gsoc-evaluation`](plugins/maintainer/skills/gsoc-evaluation/SKILL.md) | Preparing the midterm and final evaluations of GSoC contributors |

### `admin`: AOSSIE-Org admins

| Skill | Use it for |
|---|---|
| [`aossie-github-admin`](plugins/admin/skills/aossie-github-admin/SKILL.md) | `gh` recipes and confirmation rules for org administration |
| [`aossie-new-repo`](plugins/admin/skills/aossie-new-repo/SKILL.md) | Creating a repo from Template-Repo, also when a project graduates |
| [`aossie-archive-repo`](plugins/admin/skills/aossie-archive-repo/SKILL.md) | Archiving a repo cleanly |

## Install

**Claude Code**

```
/plugin marketplace add AOSSIE-Org/.skills
/plugin install contributor@aossie
```

Install `maintainer@aossie` and `admin@aossie` the same way if they apply to you. Both depend on
`contributor` and install it too. Update with `/plugin marketplace update aossie`.

**Other agents** (Codex, Cursor, OpenCode, Gemini CLI, …): clone the repo and point your agent at
the `plugins/<plugin>/skills/` folders, for example:

```bash
git clone https://github.com/AOSSIE-Org/.skills ~/.aossie-skills
mkdir -p .agents/skills
ln -s ~/.aossie-skills/plugins/contributor/skills/* .agents/skills/
```

Maintainers and admins need the `contributor` skills as well as their own.

## Contributing

Skills run inside other people's agents, so a bad change here reaches every contributor. Every
change needs review by an AOSSIE admin (see [CODEOWNERS](.github/CODEOWNERS)). Before opening a PR:

- Write `description` as a trigger ("Use when …"), not a feature summary.
- Keep `SKILL.md` short; move detail into `references/`.
- Skills must work in any AOSSIE repo: don't assume files that only some repos have.
- Base rules on [AOSSIE-Org/Info](https://github.com/AOSSIE-Org/Info) and link to it rather than
  copying long passages.
- Disclose AI use in the PR, per AOSSIE's [rules on using AI](https://github.com/AOSSIE-Org/Info/blob/main/CONTRIBUTING.md#using-ai).
- Check the manifests: `claude plugin validate .`

Discussion happens on [AOSSIE's Discord](https://discord.gg/xnmAPS7zqB).

## License

GPL-3.0. See [LICENSE](LICENSE). © 2026 AOSSIE
