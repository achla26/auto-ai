# Brainstorm & Plan — tech-news-bot

> **Status: PLANNING ONLY.** No bot code is being built yet.
> This document records the owner's ideas and decisions so far,
> shows how the bot will *feel* to use, and lists what to decide next.
> Build starts only after the owner approves the final plan.

---

## 1. The idea in one line

> Every morning, a Telegram bot sends you the day's important tech and
> cyber news — in **simple words and easy bullet points**, with **no
> confusing tech jargon** — and you **chat with it** to read more,
> ask for simpler explanations, or skip to the next story.

## 2. Decisions made (Round 1 — owner answers)

| Question | Owner's choice |
|---|---|
| Where? | **Telegram — interactive, like a chat** (buttons + replies, not one-way spam) |
| When? | **Daily morning digest** |
| How much detail? | **Simple points, zero jargon** — written so a non-developer easily understands |
| Topics? | **All tech** — cyber security, AI, gadgets/phones, apps, big companies, new updates |

Key insight from the owner: *"no tech jargons… I get confused, it
should be simple, easy in points."* → The #1 design rule of this bot:
**if a sentence needs a computer dictionary, rewrite it.**

## 3. How it will feel — mock Telegram chat

This is the interactive chat experience we are planning:

```
☀️ Good morning! Your tech news is ready.
   Today: 8 important stories · about 3 minutes to read

[ 📖 Start Reading ]   [ ⚡ Biggest Story First ]   [ ⏰ Later ]

─────────────────────────────────────────────

🛡️ CYBER NEWS · Story 1 of 8

🔐 Big company says hackers stole customers' passwords

• What happened?
  Hackers broke into the company's computer system and copied
  people's email addresses and passwords.
• Who is affected?
  Anyone who has an account there — especially people who
  reuse the same password on many websites.
• Should you worry?
  Maybe a little. Change your password there today, and use a
  different password everywhere else.
• One thing to do now:
  Turn on "2-step login" — after your password, the site sends
  a code to your phone. Hackers can't get in with password alone.

[ 📖 Read Full Story ] [ 🔍 Explain Even Simpler ]
[ ⚠️ Why Does This Matter? ] [ ⏭️ Next Story ]

─────────────────────────────────────────────

(You tap: 🔍 Explain Even Simpler)

Bot:  Simple version —
  "Think of your password like your house key. Someone copied
   your key. So change the lock (your password) and add a second
   lock (2-step login) so they can't open the door."

[ ⏭️ Next Story ] [ 🔖 Save This ] [ 🔗 Original Source ]

─────────────────────────────────────────────

🤖 AI NEWS · Story 2 of 8
...
```

And because it's a **chat**, the owner can also just type things like:

- `only cyber` → shows only cyber stories
- `more AI` → shows more AI stories
- `explain simpler` → re-explains the current story very simply
- `save` → bookmarks the story to read later
- `what's most important today?` → gives the top 3 in one message
- `/news` → start today's reading anytime
- `/later` → pause, bot remembers where you stopped

**Morning message is the start, not a wall of text.** The owner reads
at their own pace, one story at a time, tapping buttons. That is what
"interactive mode but in Telegram like chat" means in this plan.

## 4. The "no jargon" rules (very important)

Every story the bot sends must pass these rules:

1. **Bullet points, short lines.** No long paragraphs.
2. **Everyday words first.** If a tech word is truly needed, explain
   it in the same line in brackets.
3. **Fixed simple format for every story**, so reading feels familiar:
   - 🏷️ Category (e.g. Cyber, AI, Gadgets)
   - 📰 Headline in plain words
   - • What happened?
   - • Who is affected?
   - • Should you worry?
   - • One thing you can do
   - Buttons: full story / simpler / why it matters / next
4. **Jargon translator** (auto-rewrite examples):

   | ❌ Tech jargon | ✅ Bot says instead |
   |---|---|
   | MFA / 2FA | 2-step login (password + code on your phone) |
   | CVE-2026-XXXX vulnerability | A security weakness in the software that hackers can use to break in |
   | ransomware | Hackers lock your files and demand money to unlock them |
   | phishing | Fake messages pretending to be a real company, to steal your password |
   | zero-day | A newly found weakness that attackers may already be using |
   | endpoint / payload / threat actor | (avoid entirely — say "hackers", "your computer/phone") |
   | breach | Hackers stole private information |
   | patch (a security patch) | A free fix from the company — install it / update your app |

5. **Tone:** friendly, like a knowledgeable friend explaining over coffee.
   Never scary headline-clickbait, never sales language.

## 5. Where the news comes from (idea list — to confirm in Round 2)

Free news sources that publish often on cyber + tech (final list to be
agreed before building):

- **Cyber:** The Hacker News, BleepingComputer, Krebs on Security,
  CISA official alerts (US government cyber warnings)
- **All tech / AI:** TechCrunch, The Verge, Ars Technica, Wired,
  plus big-company blogs (Apple, Google, Microsoft)
- **Rule:** same story from 3 sites = show once, credit the best source.
  No duplicate spam.

## 6. Behind the scenes (simple version of the plan)

```
1. COLLECT   bot gathers today's news from the agreed websites (early morning)
2. CLEAN     remove duplicates and unimportant/old stories
3. REWRITE   turn each story into simple bullet points (no jargon rules above)
4. SEND      8am-ish: "Good morning, your news is ready" + Start button
5. CHAT      owner reads story by story, taps buttons, types commands
6. REMEMBER  bot remembers: where you stopped, what you saved,
             which topics you ask for most (cyber vs AI vs gadgets)
```

Nothing here is built yet — this is the agreed *shape* of the build.

## 7. Phased plan (no rushing — one phase at a time)

| Phase | What | Status |
|---|---|---|
| **1. Brainstorm** | Ideas, mock chat, no-jargon rules (this file) | 🔄 in progress |
| **2. Confirm details** | Round-2 questions below (count, time, buttons, topics mix) | ⏳ next |
| **3. Final plan** | One-page approved plan: sources, format, schedule | not started |
| **4. Build v1** | Morning digest in Telegram + Next/Simpler buttons | not started |
| **5. Try & improve** | Owner uses it for a few days, tells bot what's confusing | not started |
| **6. Extras (later)** | Save/bookmark list, weekly wrap-up, breaking alerts | not started |

## 8. Round-2 questions (owner to answer next)

1. **How many stories each morning?** e.g. 5 (quick) · 10 (balanced) · 15–20 (full)
2. **What time in the morning?** (New Zealand time — e.g. 7am, 8am, 9am?)
3. **Which buttons (to start)?** Read Full · Explain Simpler · Why It
   Matters · Next · Save — keep all, or fewer?
4. **Topic mix inside "all tech"?** Cyber first (your original ask) is
   suggested — e.g. roughly half cyber + AI, half gadgets/apps/companies.
   OK, or different?
5. **Full story link:** when tapping "Read Full Story", keep the
   original website link as well as the simple version? (Suggested: yes)

Answers to these lock the **Final Plan (Phase 3)**. Only then do we build.
