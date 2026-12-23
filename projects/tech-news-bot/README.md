# tech-news-bot

> Roz subah 5 real tech + cyber kahaniyan ek simple dashboard page pe —
> chhoti si kahani, seekh, 2 naye English words. Boring nahi, 5 minute me khatam.

- **Status:** 🚀 Phase 2 chal raha hai — real news test
- **Created:** 2026-12-23
- **Repo location:** `projects/tech-news-bot/` in `achla26/auto-ai`
- **Plan / peeche ki baat:** [`BRAINSTORM.md`](BRAINSTORM.md) · **Design:** [`template.html`](template.html)

## Phases

| Phase | Kaam | Status |
|---|---|---|
| 1 | Template / design | ✅ hogaya (template.html) |
| 2 | Real news RSS se test (`fetch_news.py`) | 🔄 **abhi yehi chal raha hai** |
| 3 | LLM se khabar ko mazedaar chhoti kahani banana | ⏳ baaki (free LLM key lagegi) |
| 4 | 5 real kahaniyan dashboard pe (`index.html`) | 🔄 cards ready, news.json se aayengi |
| 5 | Roz subah auto update | 🔄 GitHub Actions laga diya (`.github/workflows/tech-news-daily.yml`), main pe merge hone ke baad chalega |

## Files

```
tech-news-bot/
├── fetch_news.py       ← RSS se real news, data/news.json banata hai (sirf stdlib)
├── test_fetch_news.py  ← offline test: python3 test_fetch_news.py
├── index.html          ← dashboard (news.json -> live RSS test -> Hacker News fallback)
├── template.html       ← pehla design example (nakli kahaniyan, sirf dikhne ke liye)
├── data/news.json      ← GitHub script roz yahan nayi khabar likhega (abhi khaali)
├── BRAINSTORM.md       ← soch / plan
└── .env.example        ← baad me LLM key ke liye placeholder
```

## Kaise chalega

```bash
# Local test (internet chahiye — sandbox me bahar ki sites block hain, GitHub pe chalega)
python3 fetch_news.py --limit 5
python3 test_fetch_news.py          # offline parser test, hamesha chalega
python3 -m http.server 8011         # phir http://localhost:8011 kholo
```

## Tech stack (sab free)

- Page: HTML / CSS / JS (ek file)
- News script: Python, sirf standard library — koi install nahi
- News: RSS feeds (BleepingComputer, The Hacker News, TechCrunch, The Verge)
- Roz auto: GitHub Actions · Website: GitHub Pages (main pe merge ke baad on hoga)
- Story rewrite (Phase 3): free LLM key (Gemini/Groq) — GitHub Secrets me rahegi.
  Key kaise leni hai: `.env.example` dekho. **Key chat me kabhi mat bhejo.**

## Security note

API key code me kabhi nahi — sirf GitHub Secrets. News text hamesha
escape karke dikhta hai, source link hi asli hai, koi login/data nahi.
