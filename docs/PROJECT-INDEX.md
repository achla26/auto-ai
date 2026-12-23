# Project Index

Registry of every project living in this repo.
**AI agents: check here before creating anything new** (avoid duplicates),
and add/update a row whenever you create or materially change a project.

| Project | Description | Folder | Status |
|---|---|---|---|
| [tech-news-bot](projects/tech-news-bot/) | Simple daily tech and cyber news on a web page dashboard (not Telegram), easy points, no jargon | `projects/tech-news-bot/` | in-progress (planning) |

## How to add a project

```bash
./scripts/new-project.sh <project-name> "<one-line description>"
```

This scaffolds `projects/<project-name>/` from `templates/new-project/`
and appends a row to the table above. Status values: `scaffolded`,
`in-progress`, `active`, `paused`, `archived`.
