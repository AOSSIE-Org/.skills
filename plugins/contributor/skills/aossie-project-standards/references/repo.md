# Repo: REPO-01 to REPO-15

## README (REPO-01 to REPO-05)

- Start from the [template](https://github.com/AOSSIE-Org/Template-Repo/blob/main/README.md). Replace every
  `TODO`, `{repo}` and example, and delete sections that do not apply: an empty "Backend" section
  is worse than none.
- Show the project's logo next to AOSSIE's.
- Give the exact commands to install, run, build and test, and run them yourself from a clean
  checkout. State required versions.
- Link to the project's own Discord channel (`https://discord.com/channels/1022871757289422898/<channel-id>`).
  If it has none, link to the server and say so.
- Describe only what exists. Put plans in a section named "Roadmap", if anywhere.
- Contribution rules live in [Info](https://github.com/AOSSIE-Org/Info/blob/main/CONTRIBUTING.md). Do not
  write a separate `CONTRIBUTING.md` unless the project has rules of its own; put short ones in the
  README.

## AGENTS.md (REPO-06)

Agents read it on every task, so keep it short and specific: what the project is, the stack, exact
commands, what belongs in each folder, and rules that an agent could not guess from the code ("all
data stays in IndexedDB", "never edit `generated/`"). Leave out generic advice ("write clean
code"). Keep it true: update it in the same change that makes it wrong. `CLAUDE.md` contains only
`@AGENTS.md`.

## Mature projects only

- **MAINTAINERS.md (REPO-07):** ask who the maintainers and mentors are; never guess names.
- **.coderabbit.yaml (REPO-08):** start from the template, then add `path_instructions` for this
  project's folders (what to look for in contracts, components, tests) and `path_filters` that
  exclude generated files, lock files and assets.
- **About section (REPO-09 to REPO-11):** needs write access. Give a maintainer the command:
  `gh repo edit AOSSIE-Org/<repo> --description "..." --homepage "https://..." --add-topic ...`.
  Description: one sentence, for users. Topics: purpose, platform, stack and themes; 5 to 15.
- **Scorecard badges (REPO-12):** replace `{repo}` in both URLs. The badge works only after the
  Scorecard workflow has run on the default branch with `publish_results: true`. Open the badge's
  URL to check.
- **BestPracticesChecklist.md (REPO-13 to REPO-15):** tick an item only with a link or note as
  evidence. Use `[~]` with a reason if it does not apply. Items about a person's knowledge or
  conduct (`know_secure_design`, `know_common_errors`, response times) are for the maintainer to
  answer, not for you. Many reporting items are met by GitHub Issues and AOSSIE's default
  `SECURITY.md`.
