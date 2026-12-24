---
name: aossie-architecture
description: AOSSIE's architectural values and standards ("sunny" local-first apps, bring-your-own-key, provider choice, static frontends, smart-contract and REST conventions). Use when designing, adding or restructuring features, choosing a dependency, storage or backend, or integrating a paid API in an AOSSIE project.
---

# AOSSIE architecture standards

The repo's own `AGENTS.md` and existing code come first: follow the patterns already there.
When the repo is silent, apply these org-wide values, in this order.

## 1. "Sunny": local-first, cloud-free

AOSSIE prefers software that runs on the user's own device and does not depend on servers that
AOSSIE would have to pay for, or that could disappear.

- Store user data on the device (IndexedDB or localStorage on the web, device storage on mobile),
  and offer export/import to a file as backup.
- Web frontends: client-side only, static export, deployable to GitHub Pages. Do not add
  server-side rendering, API routes or Vercel-only features unless the project already needs them.
- Communication between users: prefer decentralised transports (e.g. Nostr, Waku) over a
  central server.
- Svelte is welcome for new frontends.

## 2. Bring your own key, and offer a choice

- Never ship an AOSSIE-owned API key. The user enters their own key in the settings (stored in
  localStorage), with instructions on how to get one.
- Where a paid or closed API is used (LLMs, maps, translation), support alternatives and let the
  user choose, e.g. a cloud LLM, a local Ollama model or an in-browser model.
- Guide first-time users through this configuration.

## 3. Deviations need maintainer agreement

Before adding a framework, a backend, a database, a state-management library, or a new top-level
folder structure, stop and tell the contributor to agree it with the maintainers in the project's
Discord channel. Say which rule above the change would bend.

## 4. Stack-specific references

Load only the one that matches the code being changed:
- Smart contracts (Solidity): [web3-standards.md](references/web3-standards.md)
- REST APIs (when a backend is justified): [rest-standards.md](references/rest-standards.md)
- Next.js/React frontends: [nextjs-standards.md](references/nextjs-standards.md)

## 5. Requirements for the finished project

This skill is about design. What the project must have (branding, tests, metadata, releases, audits)
is in the `aossie-project-standards` skill. Use it too when starting a project or adding a component.
