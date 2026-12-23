# Branching — folders for projects, branches for work

## Core idea

| Question | Answer |
|---|---|
| How are projects separated from each other? | **Folders** under `projects/` on `main`. |
| How is work-in-progress separated from stable work? | **Branches** — short-lived, merged back into `main`. |

You do **not** need a permanent branch per project. Permanent
per-project branches drift apart, duplicate the index, and make
merging painful. Folders on `main` are the permanent structure;
branches are temporary containers for a task.

```
main ──●─────●─────●─────●──────────────▶  (all project folders live here)
        \     \     \
         ●     ●     ●                       (feature branches, merged & deleted)
      project/   feat/my-app-   docs/…
      portfolio…   login
```

## Branch names

| Prefix | Use | Example |
|---|---|---|
| `project/<name>` | Creating a whole new project | `project/portfolio-site` |
| `feat/<project>-<task>` | Feature or fix inside a project | `feat/my-app-login` |
| `docs/<task>` | Documentation only | `docs/update-readme` |
| *(tool-generated)* | Some tools auto-create session branches (e.g. Arena: `arena/<id>-auto-ai`) — use it as-is and PR into `main`. | `arena/e83019f4-auto-ai` |

## Workflow

1. Branch from `main` (or use the tool's auto-created session branch).
2. Do **one** task: create/update one project folder (+ its
   `docs/PROJECT-INDEX.md` row if new/changed).
3. Commit with a scoped message: `feat(my-app): …`, `project(portfolio-site): scaffold …`
4. Open a PR into `main` (where supported), review, merge, delete branch.
5. `main` always stays runnable/browsable; every merged project shows
   up as a folder under `projects/`.

## When would a long-lived branch make sense?

Only if a project needs a genuinely different, long-running line of
work (e.g. a major rewrite kept separate for months). Default answer:
**no — use a folder, plus short-lived task branches.** If in doubt,
ask the owner before creating anything long-lived.
