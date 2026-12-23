# Project Index

Registry of every project living in this repo.
**AI agents: check here before creating anything new** (avoid duplicates),
and add/update a row whenever you create or materially change a project.

| Project | Description | Folder | Status |
|---|---|---|---|
| *(none yet)* | Tell any AI connected to this repo to create the first project | `projects/` | — |

## How to add a project

```bash
./scripts/new-project.sh <project-name> "<one-line description>"
```

This scaffolds `projects/<project-name>/` from `templates/new-project/`
and appends a row to the table above. Status values: `scaffolded`,
`in-progress`, `active`, `paused`, `archived`.
