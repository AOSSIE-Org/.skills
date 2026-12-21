---
name: aossie-new-repo
description: Create a new AOSSIE-Org repository the standard way, from Template-Repo, with description, topics, labels and initial issues. Use when an AOSSIE admin asks to create, start or set up a new project repository.
---

# Creating a new AOSSIE-Org repo

1. Agree with the admin on: name (PascalCase or the project's brand name), one-line description,
   topics (at least one theme, e.g. `education`, `open-money`, `sunny`), public/private.
2. Check the name is free: `gh repo view AOSSIE-Org/<Name>` should fail.
3. Show the plan, get a yes, then:
   ```bash
   gh repo create AOSSIE-Org/<Name> --public --template AOSSIE-Org/Template-Repo --description "<desc>"
   gh repo edit AOSSIE-Org/<Name> --add-topic <t1> --add-topic <t2>
   gh label clone AOSSIE-Org/Template-Repo -R AOSSIE-Org/<Name> --force
   ```
4. Tell the admin which `TODO` placeholders the template left (README, `AGENTS.md`) and offer to
   fill them from what they know about the project.
5. Offer to seed initial issues with the `aossie-seed-issues` skill.
6. Remind the admin of things only they can do: Discord channel and roles for the project,
   adding the project to the Website, and mentors and maintainers.
