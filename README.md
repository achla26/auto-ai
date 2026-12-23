# auto-ai

> **One repo. Many projects. One access grant.**
>
> This repository is a single workspace for AI-assisted projects.
> Give any AI access to **only this repo** — it can create and work on
> as many projects as needed, each in its own folder under `projects/`.
> No need to give any AI full GitHub access or access to other repos.

---

## How it works

```
auto-ai/
├── README.md                 ← you are here (overview for humans)
├── AGENTS.md                 ← read-first rules for ANY AI agent
├── CLAUDE.md                 ← pointer to AGENTS.md (for Claude-based tools)
├── docs/
│   ├── AI-ACCESS.md          ← how to give an AI access + copy-paste prompt
│   ├── BRANCHING.md          ← folder vs. branch strategy
│   └── PROJECT-INDEX.md      ← registry of all projects in this repo
├── templates/
│   └── new-project/          ← template every new project starts from
├── scripts/
│   └── new-project.sh        ← create a new project folder in one command
└── projects/
    ├── README.md             ← rules for the projects/ folder
    ├── <project-name>/       ← one self-contained folder per project
    └── <another-project>/    ← ...
```

**Folders separate projects. Branches separate work-in-progress.**
Projects live side-by-side on `main` as folders; short-lived branches
are used per task and merged back. See [docs/BRANCHING.md](docs/BRANCHING.md).

## For you (repo owner)

1. **Give an AI only this repo** — clone/share
   `https://github.com/achla26/auto-ai` and nothing else.
2. Paste the prompt from [docs/AI-ACCESS.md](docs/AI-ACCESS.md)
   (or simply tell the AI: *"Read AGENTS.md in this repo and follow it"*).
3. Ask for what you want in plain words, e.g.:
   *"Create a project called portfolio-site — a personal website in projects/portfolio-site, following AGENTS.md."*
4. Review the result, then merge its branch/PR into `main`.

That's it. Every AI works the same way, in the same place.

## For any AI reading this

Start with **[AGENTS.md](AGENTS.md)** — it is the single source of truth
for how to work in this repo. Do not work outside this repo, do not ask
for access to other repos or full GitHub access, and put every new
project in its own folder under `projects/`.

## Creating a new project

Manually: copy `templates/new-project/` to `projects/<your-project-name>/`
and fill in its `README.md`.

Or with the helper script:

```bash
./scripts/new-project.sh my-app "Short one-line description"
# creates projects/my-app/ and registers it in docs/PROJECT-INDEX.md
```

## Projects

See the live registry: **[docs/PROJECT-INDEX.md](docs/PROJECT-INDEX.md)**

| Project | Description | Folder |
|---|---|---|
| *(none yet)* | Tell any AI connected to this repo to create the first one | `projects/` |

## Rules (short version — full version in AGENTS.md)

- ✅ Everything inside this repo only. One folder per project under `projects/`.
- ✅ New project ⇒ start from `templates/new-project/`, update `docs/PROJECT-INDEX.md`.
- ✅ Short-lived branches per task, merged into `main`.
- ❌ No project files in the repo root, no secrets / `.env` / `node_modules` committed.
- ❌ Never ask for full GitHub access or other repositories.
