# Giving an AI access — this repo only

The owner does **not** give any AI full GitHub access.
Every AI gets access to **this repo only**: `achla26/auto-ai`.
Inside it, the AI can create as many projects as asked — each as a
folder under `projects/` — following [`AGENTS.md`](../AGENTS.md).

## How to give access (owner checklist)

Depending on the tool, do one of these — always scoped to this repo:

| Tool type | What to do |
|---|---|
| **Arena Agent Mode** | Connect/open only this repo (`achla26/auto-ai`) for the session. |
| **ChatGPT / Claude / Chat** (upload/clone) | Clone or attach only this repo; paste the prompt below. |
| **Cursor / VS Code / Copilot** locally | Clone this repo and open *that folder* — nothing above it. |
| **GitHub-connected AI** | Authorize **only this repository** if the tool asks which repos to allow — never "all repositories". |

> Golden rule: if a tool offers "access to all repositories/organizations",
> pick **only this repo**. If it can't be scoped, clone this repo locally
> and open just that folder.

## Copy-paste prompt

Paste this into any new AI chat (with the repo attached/cloned),
then add your request at the end:

```
Work only in this repository: achla26/auto-ai
Read AGENTS.md at the repo root first and follow it exactly.
Never ask for full GitHub access or other repositories.

My request:
<e.g. "Create a new project called portfolio-site — a personal
portfolio website. Put it in projects/portfolio-site, scaffold it
from templates/new-project/, fill in its README, and register it
in docs/PROJECT-INDEX.md.">
```

Short version:

```
Read AGENTS.md in this repo and follow it. Create the project in
projects/<name>/. <your request>
```

Most tools pick up `AGENTS.md` (and `CLAUDE.md` for Claude-based tools)
automatically — but pasting the prompt above removes all doubt.

## What the AI will do with this setup

1. Read `AGENTS.md` → check `docs/PROJECT-INDEX.md` for existing projects.
2. Create/scaffold `projects/<name>/` from `templates/new-project/`.
3. Build everything inside that folder, on a branch.
4. Register the project in `docs/PROJECT-INDEX.md`, commit, and (where
   supported) open a PR → you merge into `main` to publish it.

## Promoting / removing a project

- **Promote** (give it its own repo later): copy `projects/<name>/`
  out into a new repo — it's self-contained by design.
- **Remove**: delete its folder and its row in `docs/PROJECT-INDEX.md`
  (ask the AI, or do it yourself in a `docs/` or `chore/` change).
