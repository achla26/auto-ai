# AGENTS.md — Instructions for any AI working in this repo

> This file is the **single source of truth** for AI agents.
> It is read by Arena, Cursor, Codex, Copilot and other tools,
> and Claude-based tools via `CLAUDE.md` (which points here).
>
> **Owner's intent:** the owner gives AI access to *this repo only*
> (`achla26/auto-ai`). All projects live here as folders.
> You never need — and must never ask for — full GitHub access
> or access to any other repository.

---

## 1. Scope — strict

- Work **only inside this repository**. Never create/edit files outside it.
- Never ask for credentials, tokens, full GitHub access, or other repos.
- If a task seems to need another repo, stop and tell the owner —
  put the work in a folder here instead.

## 2. Layout — one folder per project

| Path | What goes there |
|---|---|
| `projects/<project-name>/` | **All project code.** One self-contained folder per project. |
| `templates/new-project/` | Starting template for new projects (read-only unless improving the template). |
| `docs/` | Owner/AI guides: `AI-ACCESS.md`, `BRANCHING.md`, `PROJECT-INDEX.md`. |
| Repo root | Only `README.md`, `AGENTS.md`, `CLAUDE.md`, `.gitignore`, and the folders above. **No project code in the root.** |

- Project folder names: lowercase kebab-case (`my-app`, `portfolio-site`).
- Each project folder must contain its own `README.md` (from the template):
  what it is, how to run it, tech stack, status.
- A project is **self-contained**: its code, config examples, and assets
  live inside its own folder so it can be moved/copied out later if needed.

## 3. Creating a new project

Before creating anything, check `docs/PROJECT-INDEX.md` and `projects/`
so you don't duplicate an existing project.

Then either:

```bash
./scripts/new-project.sh <project-name> "<one-line description>"
```

or manually:

1. Copy `templates/new-project/` → `projects/<project-name>/`
2. Fill in that folder's `README.md` (replace the `{{...}}` placeholders).
3. Add one row for it to `docs/PROJECT-INDEX.md`.
4. Build the project entirely inside `projects/<project-name>/`.

Existing project work: edit only that project's folder (plus its row in
`docs/PROJECT-INDEX.md` if its status/description changed).
Don't refactor other projects unless the owner explicitly asks.

## 4. Branches

- `main` is the stable home of all project folders. Never leave broken
  work on `main`.
- Do work on a short-lived branch, then merge back into `main` (via PR
  when the tool supports it):
  - `project/<project-name>` — creating a whole new project, e.g. `project/portfolio-site`
  - `feat/<project-name>-<task>` — a feature/fix inside a project, e.g. `feat/my-app-login`
  - `docs/<task>` — documentation-only changes
- Some tools (e.g. Arena) auto-create a session branch such as
  `arena/<id>-auto-ai` — that's fine; work there and open a PR to `main`.
- **Don't** create a permanent branch per project. Folders on `main`
  are the permanent separation; branches are temporary. See `docs/BRANCHING.md`.
- Commit to the current branch only. Push only that branch. Open any PR
  from that branch into `main`.

## 5. Commits & safety

- Clear commit messages, e.g. `feat(portfolio-site): add hero section`,
  `docs: update project index`, `chore: scaffold my-app from template`.
- **Never commit secrets**: no `.env`, API keys, tokens, passwords,
  credentials, or personal data. Use `.env.example` with placeholders.
- Respect `.gitignore` (and add stack-specific entries inside a project
  folder if needed: `node_modules/`, `.venv/`, `dist/`, `__pycache__/`, …).
- Don't commit build artifacts, large binaries, or generated datasets
  unless the project genuinely requires them.
- Don't delete/move/rename other projects or their folders without
  the owner asking.
- Keep changes scoped: one task per branch/PR where practical.

## 6. How to answer the owner

- Say where things were created: `projects/<name>/…`.
- Mention how to run/preview it (command or URL) and what to try.
- If you created a branch/PR, say its name and that merging it into
  `main` publishes the project alongside the others.
- Ask only when genuinely blocked; otherwise follow this file and proceed.

## 7. Quick checklist for a new-project request

- [ ] Read `docs/PROJECT-INDEX.md` — project doesn't already exist
- [ ] On a suitable branch (`project/<name>` or the tool's session branch)
- [ ] Scaffolded `projects/<name>/` from `templates/new-project/`
- [ ] Filled in `projects/<name>/README.md`
- [ ] Registered it in `docs/PROJECT-INDEX.md`
- [ ] Everything for the project lives inside its folder
- [ ] No secrets committed; `.gitignore` respected
- [ ] Verified it runs (or clearly stated what wasn't verified)
