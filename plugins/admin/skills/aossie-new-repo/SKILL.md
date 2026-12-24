---
name: aossie-new-repo
description: Create a new AOSSIE-Org repository the standard way, from Template-Repo, with description, topics, labels and the Start items of the project requirements. Use when an AOSSIE admin asks to create, start or set up a new project repository, or to graduate a project from an Incubator repo.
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
4. Clone it and meet the **Start** requirements that can be met now, with the
   `aossie-project-standards` skill (in the `contributor` plugin): replace every `TODO` and `{repo}` in
   the README, `AGENTS.md` and `MAINTAINERS.md`, fix the badge URLs, customize `.coderabbit.yaml`, set
   the homepage. Ask for what you don't know (maintainers, Discord channel). Show the changes
   before pushing.
5. Create `ProjectStatus.md` with `aossie-project-check`, and give the admin the list of what is
   still missing.
6. Remind the admin of things only they can do: Discord channel and roles for the project,
   its `<project>.aossie.org` address, adding the project to the Website, and mentors and
   maintainers.

## When an incubating project graduates

Check first that its `ProjectStatus.md` has every Start and Release item met or not applicable
(https://github.com/AOSSIE-Org/Info/blob/main/ProjectStatuses.md#mature). Then follow the steps above. The
author moves the project into the new repo. Run the check again as a mature project: the "Mature
only" requirements now apply.
