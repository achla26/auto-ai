# Brainstorm & Plan — tech-news-bot

> **Status: PLANNING ONLY.** No code is being built yet.
> This file saves the owner's ideas and choices, so we build the
> right thing later — not the wrong thing quickly.

---

## 1. The idea in one line

> Every morning, you open your **web page dashboard** and see today's
> 10 important tech + cyber stories as easy cards. Click any card to
> read it in **simple bullet points, no tech jargon**. A small ask
> box on the page lets you say *"explain simpler"* or *"only cyber"*.

## 2. Owner's choices (final platform)

> Owner clarified step by step: **NOT Telegram at all** →
> simple interaction → **"like web page dashboard kind of stuff"**.
> So the project is a **web dashboard page**. Chat is only a small
> ask box *inside* the dashboard — not a separate app.

| Question | Final choice |
|---|---|
| Where? | **Web page dashboard** — open in browser (phone/laptop). No Telegram, no app to install |
| When? | **Daily morning** refresh (about 8am NZ time — easy to change later) |
| How much? | **Balanced = 10 stories per day** |
| Topics? | **All tech, balanced mix** — cyber, AI, gadgets, apps, big companies |
| Language? | **Simple points, zero jargon** — non-developer friendly |

## 3. How it will feel — mock dashboard

```
┌──────────────────────────────────────────────────┐
│ 📰 Tech News Dashboard          ☀️ Wed 23 Dec     │
│ Good morning! 10 stories today · ~5 min read     │
│                                                  │
│ [ All ] [ 🛡️ Cyber ] [ 🤖 AI ] [ 📱 Gadgets ]     │
│ [ 💼 Companies ]   🔍 Search news…                │
│                                                  │
│ ┌───────────────────┐  ┌───────────────────┐     │
│ │ 🛡️ CYBER · 1h ago  │  │ 🤖 AI · 3h ago     │     │
│ │                   │  │                   │     │
│ │ 🔐 Big company:   │  │ 🧠 New AI tool    │     │
│ │ hackers stole     │  │ can now talk like │     │
│ │ passwords         │  │ a human friend    │     │
│ │                   │  │                   │     │
│ │ • What happened?  │  │ • What happened?  │     │
│ │ • Should I worry? │  │ • Why it matters? │     │
│ │                   │  │                   │     │
│ │ [ 📖 Read ]       │  │ [ 📖 Read ]       │     │
│ │ [ 🔗 Source ]     │  │ [ 🔗 Source ]     │     │
│ └───────────────────┘  └───────────────────┘     │
│                                                  │
│ ┌───────────────────┐  ┌───────────────────┐     │
│ │ 📱 GADGETS        │  │ 💼 COMPANIES      │     │
│ │ … next cards …    │  │ … next cards …    │     │
│ └───────────────────┘  └───────────────────┘     │
│                                                  │
│ 💬 Ask anything:                                 │
│ ┌────────────────────────────────────────────┐   │
│ │ explain simpler · only cyber · top 3  ──➤ │   │
│ └────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────┘
```

### Click a card → reading view

```
┌──────────────────────────────────────────────────┐
│ ← Back      🛡️ Cyber News                        │
│                                                  │
│ 🔐 Big company: hackers stole people's passwords │
│                                                  │
│ • What happened?                                 │
│   Hackers broke in and copied emails + passwords.│
│ • Who is affected?                               │
│   People with an account there.                  │
│ • Should you worry?                              │
│   Change your password today.                    │
│   Don't reuse it on other sites.                 │
│ • One thing to do:                               │
│   Turn on 2-step login (password + phone code).  │
│                                                  │
│ [ 🔍 Even Simpler ]  [ 📖 Full Story ]            │
│ [ 🔗 Original Source ]                           │
│                                                  │
│ 💬 Not clear? Type: "explain simpler" ──➤        │
└──────────────────────────────────────────────────┘
```

**Dashboard = home page with all cards + filters.**
**Reading view = one story, simple points.**
**Ask box = small chat/helper inside the page** (`explain simpler`,
`only cyber`, `top 3`) — helpful, but the page works without it.

## 4. Dashboard parts (simple list)

1. **Top bar** — title, date, "10 stories today"
2. **Category buttons** — All · Cyber · AI · Gadgets · Companies
   (click to filter, e.g. only cyber)
3. **Search box** — type a word, find stories about it
4. **Story cards** (10/day) — category tag, time, plain headline,
   2-point preview, [Read] [Source] buttons
5. **Reading view** — full story in simple points (format in §5)
6. **Ask box** — type `explain simpler`, `only cyber`, `more AI`, `top 3`
7. **Phone friendly** — cards stack up nicely on mobile browser

## 5. No-jargon rules (most important part)

1. **Bullet points, short lines.** No long paragraphs.
2. **Everyday words.** Hard word needed? Explain it same line.
3. **Same format every story:**
   - • What happened?
   - • Who is affected?
   - • Should you worry?
   - • One thing to do
4. **Word translator examples:**

   | ❌ Hard word | ✅ Dashboard will say |
   |---|---|
   | MFA / 2FA | 2-step login (password + code on your phone) |
   | vulnerability | a security weakness hackers can use |
   | ransomware | hackers lock your files, ask money to unlock |
   | phishing | fake message to steal your password |
   | breach | hackers stole private information |
   | patch | a free fix — update your app |

5. **Tone:** friendly friend explaining, not a news channel shouting.

## 6. Balanced plan (owner said "keep balanced")

- **10 stories/day** — not too few, not too many.
- **Balanced mix:** cyber + AI + gadgets/apps/companies, roughly equal.
- **Morning refresh** — open page in the morning, today's 10 are ready.

## 7. Behind the scenes (simple words)

```
Morning → system collects news from trusted websites
        → removes same story repeated 3 times
        → rewrites each story in simple points (rules above)
        → puts 10 cards on your dashboard page
You     → open dashboard → pick category → click Read → ask "simpler" if needed
```

News website list will be finalised in the final plan (Phase 3).
Ideas: The Hacker News, BleepingComputer, TechCrunch, The Verge,
Ars Technica, Wired, CISA (official cyber alerts).

## 8. Phases — one at a time, no rush

| Phase | What | Status |
|---|---|---|
| 1. Brainstorm | Idea + dashboard mock + no-jargon rules | 🔄 done, correcting |
| 2. Confirm | Dashboard page / balanced / 10 per day | ✅ done |
| 3. Final 1-page plan | Sources, card format, morning time — owner approves | ⏳ next |
| 4. Build v1 | Dashboard web page: cards, filters, reading view, ask box | not started |
| 5. Try & improve | Owner uses it, says what is confusing, we fix words | not started |
| 6. Later extras | Save/bookmark list, yesterday archive, weekly wrap-up | not started |

**No building until Phase 3 is approved.**
