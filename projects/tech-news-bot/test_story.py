#!/usr/bin/env python3
"""Phase 3 offline test — internet/key nahi chahiye. Nalao: python3 test_story.py"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_news import build_prompt, enrich_story, parse_story_json  # noqa: E402

ITEM = {"title": "Hackers stole passwords from a big company",
        "link": "https://example.com/a", "source": "ExampleCyber", "category": "cyber",
        "summary": "Hackers broke in last night. They stole many passwords. The company said sorry."}

# 1) Prompt me rules + asli article hona chahiye
prompt = build_prompt(ITEM, "ARTICLE BODY HERE")
assert "Do not invent" in prompt and "ARTICLE BODY HERE" in prompt and "Hackers stole" in prompt

# 2) Nakli LLM jawab (code fence me JSON) sahi parse ho
fake = '```json\n{"title":"Raat 2 baje darwaza khula","lines":["Ek hacker andar ghus gaya.","Usne passwords chura liye."],"seekh":"Password change karo.","words":[{"word":"stole","meaning":"chura liya"}]}\n```'
parsed = parse_story_json(fake, ITEM["title"])
assert parsed["title"] == "Raat 2 baje darwaza khula", parsed
assert parsed["words"][0]["word"] == "stole"
assert parsed["seekh"] == "Password change karo."

# 3) Galat jawab pe error (taaki fallback chal sake, khabar ruke nahi)
try:
    parse_story_json("koi json nahi hai", ITEM["title"])
    raise AssertionError("galat jawab pe error aana chahiye tha")
except ValueError:
    pass

# 4) Bina key: simple fallback (mode=rss)
os.environ.pop("GEMINI_API_KEY", None); os.environ.pop("GOOGLE_API_KEY", None); os.environ.pop("GROQ_API_KEY", None)
fb = enrich_story(ITEM, llm_caller=lambda p: (_ for _ in ()).throw(RuntimeError("call nahi hona chahiye")))
assert fb["mode"] == "rss" and fb["lines"], fb

# 5) Key ho + LLM theek jawab de toh mode=llm (article fetch fail ho toh bhi summary se chalega)
os.environ["GEMINI_API_KEY"] = "test-key"
ok = enrich_story(ITEM, llm_caller=lambda p: fake)
assert ok["mode"] == "llm" and ok["title"] == "Raat 2 baje darwaza khula", ok

# 6) Key ho lekin LLM fail kare toh fallback, rukna nahi
bad = enrich_story(ITEM, llm_caller=lambda p: (_ for _ in ()).throw(RuntimeError("down")))
assert bad["mode"] == "rss" and bad["lines"] and "down" in bad["llm_error"], bad

print("test PASS: prompt, JSON parse, bina-key fallback, LLM fail fallback — sab thik hai")
