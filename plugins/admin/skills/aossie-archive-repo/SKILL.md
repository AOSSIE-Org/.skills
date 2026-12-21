---
name: aossie-archive-repo
description: Archive an AOSSIE-Org repository cleanly (close or hand over open PRs and issues, note it in the README, then archive). Use when an AOSSIE admin asks to archive, retire or deprecate a repo, or acts on an inventory or Operation Phoenix review.
---

# Archiving an AOSSIE-Org repo

Archived repos are read-only: nobody can comment, merge or open issues afterwards. Unarchiving is
possible (`gh repo unarchive`), so archiving is reversible, but closed PRs stay closed.

1. Gather facts: last push, open PRs and issues, stars, forks, deployments, whether other repos or
   the Website reference it (`gh search code "AOSSIE-Org/<Name>" --owner AOSSIE-Org`).
2. Show them to the admin with a proposed closing message, e.g.:
   > This project is being archived by AOSSIE because it is no longer actively maintained.
   > Thank you for your contribution. If you would like to revive it, please talk to us on Discord.
3. After approval:
   ```bash
   for n in $(gh pr list -R AOSSIE-Org/<Name> --state open --json number --jq '.[].number'); do
     gh pr close $n -R AOSSIE-Org/<Name> --comment "<message>"; done
   for n in $(gh issue list -R AOSSIE-Org/<Name> --state open --json number --jq '.[].number'); do
     gh issue close $n -R AOSSIE-Org/<Name> --reason "not planned" --comment "<message>"; done
   gh repo edit AOSSIE-Org/<Name> --description "[Archived] <old description>"
   gh repo archive AOSSIE-Org/<Name> --yes
   ```
4. Report the result and the references found in step 1 that may need updating.
