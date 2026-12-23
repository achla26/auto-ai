# Project Index

Registry of every project living in this repo.
**AI agents: check here before creating anything new** (avoid duplicates),
and add/update a row whenever you create or materially change a project.

| Project | Description | Folder | Status |
|---|---|---|---|
| [tech-news-bot](projects/tech-news-bot/) | Roz 5 real tech/cyber kahaniyan simple dashboard pe — chhoti story, seekh, naye words | `projects/tech-news-bot/` | in-progress (Phase 3 ready, free LLM key baaki) |

## How to add a project

```bash
./scripts/new-project.sh <project-name> "<one-line description>"
```

This scaffolds `projects/<project-name>/` from `templates/new-project/`
and appends a row to the table above. Status values: `scaffolded`,
`in-progress`, `active`, `paused`, `archived`.
