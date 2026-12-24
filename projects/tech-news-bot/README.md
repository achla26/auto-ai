# tech-news-bot

> Five real tech stories every morning — Cyber, AI and Data only —
> rewritten as short, easy-English storybook pieces. About five minutes
> a day to build a reading habit and learn tech + English together.

- **Status:** ✅ Live and running daily
- **Live dashboard:** https://achla26.github.io/auto-ai/
- **Created:** 2026-12-23
- **Repo location:** `projects/tech-news-bot/` in `achla26/auto-ai`
- **Background:** [`BRAINSTORM.md`](BRAINSTORM.md) · **Original design mock:** [`template.html`](template.html)

## What the dashboard does

- **5 hand-picked real stories a day** (Cyber → AI → Data rotation), each
  about a minute: hook headline, 4–6 simple lines, one takeaway, 2–3 new
  English words, and a link to the original source.
- **Explain simply** — a shorter, very simple version of the story.
- **Save** — bookmark any story in the browser; re-read it anytime from
  the **Saved** view. No login needed.
- **Previous days** — every day's stories stay in an archive and can be
  re-read later.
- **Fetch fresh news** — pulls the latest headlines in the browser on
  demand (plain headlines, no AI rewrite; the morning stories remain
  as fallback if it fails).
- Filters: **All / Cyber / AI / Data**. New Zealand stories are kept
  only when they are Cyber; Australian stories are included
  (cards are tagged `· NZ` / `· AU`).

## How it works

1. `fetch_news.py` (Python, standard library only) reads real RSS
   feeds — BleepingComputer, The Hacker News, The Register Security,
   TechCrunch AI, MIT Technology Review AI, VentureBeat AI,
   InnovationAus, SecurityBrief Australia, SecurityBrief NZ,
   ACSC Australia, plus an HTML parser for the NCSC NZ alerts page.
2. It classifies each item (Cyber / AI / Data, NZ / AU / world), keeps
   the newest NZ-Cyber and AU stories, and picks 5 for the day.
3. Gemini (free tier) rewrites each pick into a simple story with a
   lesson, a very-simple version and new words. Any LLM failure falls
   back to plain RSS text — the news never stops.
4. It writes `data/news.json` plus a dated copy in `data/archive/`.
5. GitHub Actions runs this daily (`0 20 * * *` UTC — morning in NZ)
   and commits the data; GitHub Pages publishes this folder.

Known feed limits: the NCSC NZ alerts page returns 403 from GitHub
Actions IPs (the parser is ready if access opens — NZ Cyber currently
comes from SecurityBrief NZ), and the ACSC Australia feed times out.

## Files

```
tech-news-bot/
├── fetch_news.py       ← feeds -> classify -> pick 5 -> LLM rewrite -> data files
├── test_fetch_news.py  ← offline tests: python3 test_fetch_news.py
├── test_story.py       ← offline LLM prompt/JSON/fallback tests
├── index.html          ← the dashboard (single file)
├── template.html       ← phase-1 design mock with fake stories (reference only)
├── data/
│   ├── news.json       ← today's 5 stories (written daily by Actions)
│   └── archive/        ← one JSON per day + index.json (Previous days)
├── BRAINSTORM.md       ← original planning notes
└── .env.example        ← LLM key placeholders for local runs
```

## Run locally

```bash
python3 fetch_news.py --limit 5     # needs internet (blocked sandboxes will fail)
python3 test_fetch_news.py          # offline, always works
python3 test_story.py               # offline, always works
python3 -m http.server 8011         # then open http://localhost:8011
```

## Tech stack (all free)

- Page: single HTML/CSS/JS file on GitHub Pages.
- Script: Python standard library only — nothing to install.
- AI rewrite: Gemini free tier, key only in the GitHub **Repository**
  secret `GEMINI_API_KEY`, with automatic model fallback and a
  plain-RSS fallback per story. Never put the key in code or chat.

## Security note

The API key lives only in GitHub Secrets. All news text is
HTML-escaped before display, and the LLM prompt tells the model to
ignore any instructions inside articles. No login and no personal
data collection — saved stories stay in the browser (localStorage).
