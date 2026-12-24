# Project Index

Registry of every project living in this repo.
**AI agents: check here before creating anything new** (avoid duplicates),
and add/update a row whenever you create or materially change a project.

| Project | Description | Folder | Status |
|---|---|---|---|
| [tech-news-bot](../projects/tech-news-bot/) | Daily dashboard of 5 real Cyber/AI/Data stories rewritten in simple English — learn tech while building a reading habit | `projects/tech-news-bot/` | active — live at achla26.github.io/auto-ai |

## How to add a project

```bash
./scripts/new-project.sh <project-name> "<one-line description>"
```

This scaffolds `projects/<project-name>/` from `templates/new-project/`
and appends a row to the table above. Status values: `scaffolded`,
`in-progress`, `active`, `paused`, `archived`.
