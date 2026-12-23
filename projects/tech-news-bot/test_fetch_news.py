#!/usr/bin/env python3
"""Offline test — internet nahi chahiye. Nalao: python3 test_fetch_news.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_news import clean_text, parse_feed, pick_balanced, short_lines  # noqa: E402

RSS = b"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>Example</title>
<item><title>Hackers stole &amp; passwords</title><link>https://example.com/a</link>
<description>&lt;p&gt;Hackers broke in last night. They stole many passwords.&lt;/p&gt;</description>
<pubDate>Wed, 23 Dec 2026 01:00:00 GMT</pubDate></item>
<item><title>New phone battery lasts 3 days</title><link>https://example.com/b</link>
<description>A new phone battery news. It lasts longer than before.</description>
<pubDate>Wed, 23 Dec 2026 02:00:00 GMT</pubDate></item>
</channel></rss>"""

items = parse_feed(RSS, "ExampleCyber", "cyber")
assert len(items) == 2, items
assert items[0]["title"] == "Hackers stole & passwords", items[0]
assert clean_text("<p>hi</p>  there") == "hi there"
assert short_lines("One line here. Second line here is long enough to read.")[0].startswith("One line")
assert len(pick_balanced([items[:1], items[1:]], 5)) == 2
print("test PASS: parser, cleaning, balanced pick — sab thik hai")
