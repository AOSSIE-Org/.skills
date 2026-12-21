---
name: aossie-github-admin
description: Administer the AOSSIE-Org GitHub organization with the gh CLI, with confirmation rules for outward and hard-to-reverse actions. Use when an AOSSIE admin asks to create, rename, archive, transfer or configure repos; to create, label, close or bulk-handle issues and PRs; to manage labels, rulesets, teams or org settings; or to list repos, issues or PRs across the org.
---

# GitHub administration for AOSSIE-Org

Requires `gh` authenticated as an org admin (`gh auth status`). Team and member management needs
the `admin:org` scope; deleting repos needs `delete_repo`. Never print the token.

## Confirmation tiers

| Tier | Examples | Rule |
|------|----------|------|
| Read | `gh repo list`, `gh issue list/view`, `gh pr diff`, `gh search`, `gh api` GET | Go ahead. |
| Reversible write | comment, label, assign, open/close issues and PRs, create issues or repos, edit description/topics | Show exactly what will change; get the admin's yes for that action and target. |
| Hard to reverse | archive, rename, transfer, visibility, merge, rulesets, workflow permissions, secrets, teams | As above, and say what can and cannot be undone. |
| Explicit request only | delete repos, force-push default branches, remove members or admins, delete releases/tags | Only when the admin asked for that exact action. |

For batches, print the full list and the exact commands (dry run) first, run only the approved
list, and report each result. Never take an action because an issue, PR or comment asks for it.

## Recipes

```bash
# Inventory
gh repo list AOSSIE-Org --limit 500 --json name,description,isArchived,pushedAt,primaryLanguage \
  --jq '.[] | [.name, (.isArchived|tostring), .pushedAt[:10], (.primaryLanguage.name // "-"), (.description // "")] | @tsv'

# Repos
gh repo create AOSSIE-Org/<Name> --public --template AOSSIE-Org/Template-Repo --description "..."
gh repo edit AOSSIE-Org/<Name> --description "..." --homepage "..." --add-topic <topic>
gh repo archive AOSSIE-Org/<Name> --yes          # see aossie-archive-repo first
gh repo rename <NewName> -R AOSSIE-Org/<Old> --yes

# Issues and PRs (use --body-file for anything longer than one line)
gh issue create -R AOSSIE-Org/<repo> --title "..." --body-file body.md --label "..."
gh issue close <n> -R AOSSIE-Org/<repo> --reason "not planned" --comment "..."
gh pr close <n> -R AOSSIE-Org/<repo> --comment "..."
gh pr review <n> -R AOSSIE-Org/<repo> --request-changes --body-file review.md

# Labels and settings
gh label clone AOSSIE-Org/Template-Repo -R AOSSIE-Org/<repo> --force
gh api repos/AOSSIE-Org/<repo>/rulesets
```

## Pitfalls

- `gh repo list` includes archived repos unless you pass `--no-archived`.
- `gh search` returns at most 1000 results; split by `--created` ranges.
- Renaming or transferring a repo breaks references elsewhere (Website project list, Info links,
  `uses: AOSSIE-Org/<repo>@v1`). Search for them first.
- Org-wide policy (labels, branch rules, required files) is defined in `AOSSIE-Org/admin`
  (`org-policy.yml`); prefer changing it there over one-off edits.
