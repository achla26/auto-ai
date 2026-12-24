#!/usr/bin/env python3
"""Phase 3 offline test — no internet or key needed. Run: python3 test_story.py"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_news import build_prompt, enrich_story, parse_story_json  # noqa: E402

ITEM = {"title": "Hackers stole passwords from a big company",
        "link": "https://example.com/a", "source": "ExampleCyber", "category": "cyber",
        "summary": "Hackers broke in last night. They stole many passwords. The company said sorry."}

# 1) The prompt must contain the rules and the original article
prompt = build_prompt(ITEM, "ARTICLE BODY HERE")
assert "Do not invent" in prompt and "ARTICLE BODY HERE" in prompt and "Hackers stole" in prompt

# 2) A fake LLM reply (JSON inside a code fence) must parse correctly
fake = '```json\n{"title":"The Door Opened at 2 AM","lines":["A hacker quietly broke into the company computer.","He stole thousands of passwords."],"lesson":"Change your password.","simple":"A hacker has copied your password. Change it today.","words":[{"word":"stole","meaning":"took secretly"}]}\n```'
parsed = parse_story_json(fake, ITEM["title"])
assert parsed["title"] == "The Door Opened at 2 AM", parsed
assert parsed["words"][0]["word"] == "stole"
assert parsed["lesson"] == "Change your password."
assert parsed["simple"].startswith("A hacker has copied")

# 3) An invalid reply must raise an error (so the fallback runs and the news does not stop)
try:
    parse_story_json("this is not json", ITEM["title"])
    raise AssertionError("invalid reply should raise an error")
except ValueError:
    pass

# 4) Without a key: simple fallback (mode=rss)
os.environ.pop("GEMINI_API_KEY", None); os.environ.pop("GOOGLE_API_KEY", None); os.environ.pop("GROQ_API_KEY", None)
fb = enrich_story(ITEM, llm_caller=lambda p: (_ for _ in ()).throw(RuntimeError("must not be called")))
assert fb["mode"] == "rss" and fb["lines"] and fb["simple"] == "", fb

# 5) With a key and a good LLM reply: mode=llm (also works from the summary if the article fetch fails)
os.environ["GEMINI_API_KEY"] = "test-key"
ok = enrich_story(ITEM, llm_caller=lambda p: fake)
assert ok["mode"] == "llm" and ok["title"] == "The Door Opened at 2 AM" and ok["simple"], ok

# 6) With a key but the LLM fails: fallback, never stop
bad = enrich_story(ITEM, llm_caller=lambda p: (_ for _ in ()).throw(RuntimeError("down")))
assert bad["mode"] == "rss" and bad["lines"] and "down" in bad["llm_error"], bad

print("test PASS: prompt, JSON parse, no-key fallback, LLM-failure fallback — all good")
