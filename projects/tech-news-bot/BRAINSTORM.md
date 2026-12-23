# Brainstorm & Plan — tech-news-bot

> **Status: PLANNING ONLY.** No code is being built yet.
> This file saves the owner's ideas and choices, so we build the
> right thing later — not the wrong thing quickly.

---

## 1. The idea in one line

> Every morning, you open a **simple chat page** (like this chat).
> The bot sends the day's important tech + cyber news in **easy
> bullet points, no tech jargon**. You reply in chat, tap **Next**,
> or ask **"explain simpler"** — at your own speed.

## 2. Owner's corrected choices

> Correction from owner: *"I said NOT Telegram — bas simple chat,
> not at all. Keep balanced."*
> So Telegram is **removed completely** from this plan.

| Question | Final choice |
|---|---|
| Where? | **Bas simple chat page** — open in browser, chat like here. No Telegram, no app to install |
| When? | **Daily morning** (about 8am NZ time — easy to change later) |
| How much? | **Balanced = 10 stories per day** |
| Topics? | **All tech, balanced mix** — cyber, AI, gadgets, apps, big companies |
| Language? | **Simple points, zero jargon** — non-developer friendly |

## 3. How it will feel — mock simple chat

```
┌─────────────────────────────────────────┐
│  📰 Tech News Chat              ● online │
├─────────────────────────────────────────┤
│                                         │
│  Bot: ☀️ Good morning!                   │
│       Today's news is ready —            │
│       10 stories · about 5 minutes       │
│                                         │
│       [ 📖 Start Reading ]               │
│                                         │
│  ─────────────────────────────────────  │
│                                         │
│  Bot: 🛡️ CYBER · Story 1 of 10          │
│                                         │
│  🔐 Big company: hackers stole          │
│     people's passwords                   │
│                                         │
│  • What happened?                        │
│    Hackers broke in and copied emails    │
│    and passwords.                        │
│  • Who is affected?                      │
│    People with an account there.         │
│  • Should you worry?                     │
│    Change your password today.           │
│    Don't reuse it on other sites.        │
│  • One thing to do:                      │
│    Turn on 2-step login — password +     │
│    code on your phone.                   │
│                                         │
│  [ 📖 Full Story ] [ 🔍 Simpler ]        │
│  [ ⏭️ Next Story ]  [ 🔗 Source ]         │
│                                         │
│  You: explain simpler                    │
│                                         │
│  Bot: Simple version —                   │
│  "Your password is like your house key.  │
│   Someone copied it. Change the lock,    │
│   and add a second lock."                │
│                                         │
│  [ ⏭️ Next Story ]                       │
│                                         │
│  ┌─────────────────────────────────┐    │
│  │ Type: next · only cyber ·       │    │
│  │ simpler · more AI …       [ ➤ ] │    │
│  └─────────────────────────────────┘    │
└─────────────────────────────────────────┘
```

You can also just type in chat:

- `next` → next story
- `explain simpler` → same story, even simpler words
- `only cyber` → show only cyber news
- `more AI` → show more AI news
- `top 3` → only the 3 most important stories
- `save` → save this story (later phase)

**Bas simple chat.** No Telegram. No new app. Open page → chat → read.

## 4. No-jargon rules (most important part)

1. **Bullet points, short lines.** No long paragraphs.
2. **Everyday words.** Hard word needed? Explain it same line.
3. **Same format every story** (so reading feels easy and familiar):
   - • What happened?
   - • Who is affected?
   - • Should you worry?
   - • One thing to do
4. **Word translator examples:**

   | ❌ Hard word | ✅ Bot will say |
   |---|---|
   | MFA / 2FA | 2-step login (password + code on your phone) |
   | vulnerability | a security weakness hackers can use |
   | ransomware | hackers lock your files, ask money to unlock |
   | phishing | fake message to steal your password |
   | breach | hackers stole private information |
   | patch | a free fix — update your app |

5. **Tone:** friendly friend explaining, not a news channel shouting.

## 5. Balanced plan (owner said "keep balanced")

- **10 stories/day** — not too few, not too many.
- **Balanced mix:** cyber + AI + gadgets/apps/companies, roughly equal.
  Cyber is important (your first ask) but does not fill the whole day.
- **Core buttons only to start:** Full Story · Explain Simpler ·
  Next Story · Source link. Save/bookmarks can come later.

## 6. Behind the scenes (simple words)

```
Morning → bot collects news from trusted websites
        → removes same story repeated 3 times
        → rewrites each story in simple points (rules above)
        → puts them in your simple chat page
You     → open chat page → Start Reading → Next / Simpler / Full Story
```

News websites list will be finalised in the final plan (Phase 3).
Ideas: The Hacker News, BleepingComputer, TechCrunch, The Verge,
Ars Technica, Wired, CISA (official cyber alerts).

## 7. Phases — one at a time, no rush

| Phase | What | Status |
|---|---|---|
| 1. Brainstorm | Idea + simple chat mock + no-jargon rules | 🔄 done, fixing |
| 2. Confirm | Where / when / how many / mix | ✅ done (simple chat, balanced, 10/day) |
| 3. Final 1-page plan | Sources, format, morning time — owner approves | ⏳ next |
| 4. Build v1 | Simple chat page + morning news + Next/Simpler buttons | not started |
| 5. Try & improve | Owner uses it, says what is confusing, we fix words | not started |
| 6. Later extras | Save list, weekly wrap-up, breaking alerts | not started |

**No building until Phase 3 is approved.**
