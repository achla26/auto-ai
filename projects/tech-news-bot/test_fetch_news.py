#!/usr/bin/env python3
"""Offline test — no internet needed. Run: python3 test_fetch_news.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_news import (  # noqa: E402
    classify_category,
    classify_region,
    clean_text,
    parse_feed,
    parse_ncsc_alerts,
    pick_balanced,
    pick_daily,
    short_lines,
)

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
assert items[0]["region"] == ""
assert clean_text("<p>hi</p>  there") == "hi there"
assert short_lines("One line here. Second line here is long enough to read.")[0].startswith("One line")
assert len(pick_balanced([items[:1], items[1:]], 5)) == 2

# Category rules: cyber first, then data, then AI; feed hint as last fallback
assert classify_category("Hackers stole passwords in a data breach", "ai") == "cyber"
assert classify_category("New dataset helps data science teams", "ai") == "data"
assert classify_category("A new LLM model for enterprises", "cyber") == "ai"
assert classify_category("Company announces quarterly results", "data") == "data"
assert classify_category("Company announces quarterly results", "weird") == "ai"

# Region rules: NZ and AU words, link domains, then the feed hint
assert classify_region("Auckland hospital hit by ransomware", "https://example.com/x") == "NZ"
assert classify_region("Sydney data centre plan", "https://example.com/x") == "AU"
assert classify_region("Global AI launch", "https://example.com/x") == ""
assert classify_region("Local announcement", "https://www.rnz.co.nz/news/1", "ai") == "NZ"
assert classify_region("Local announcement", "https://example.com/x", "au") == "AU"

# Daily pick: NZ is kept only for cyber, NZ cyber and AU are reserved first
def item(title, category, region, day):
    return {"title": title, "link": f"https://example.com/{title}", "summary": "",
            "published": f"Wed, {day:02d} Dec 2026 01:00:00 GMT",
            "source": f"Feed{day}", "category": category, "region": region}

pool = [[
    item("nz gadget story", "ai", "NZ", 10),          # NZ but not cyber -> must be excluded
    item("nz hospital hack", "cyber", "NZ", 9),       # NZ cyber -> reserved
    item("au ai story", "ai", "AU", 8),               # AU -> reserved
    item("global breach", "cyber", "", 7),
    item("global dataset", "data", "", 6),
    item("global ai model", "ai", "", 5),
]]
# NCSC alerts page (HTML, no RSS): titles are link text, category prefix is stripped,
# pagination, subscribe and short links are ignored
page = """<html><body>
<a href="/alerts/cve-2026-test-affecting-cisco/">Vulnerability alerts CVE-2026 test affecting Cisco</a>
<a href="https://www.ncsc.govt.nz/alerts/teams-attack/">Threat actors exploiting Microsoft Teams to steal data</a>
<a href="/alerts/?start=12">Next page</a>
<a href="/alerts/">Subscribe to latest alerts</a>
<a href="/alerts/short/">Short</a>
</body></html>"""
alerts = parse_ncsc_alerts(page, "NCSC NZ Alerts", "cyber", "nz")
assert len(alerts) == 2, alerts
assert alerts[0]["title"] == "CVE-2026 test affecting Cisco", alerts
assert alerts[0]["link"] == "https://www.ncsc.govt.nz/alerts/cve-2026-test-affecting-cisco/"
assert alerts[1]["region"] == "nz"

picked = pick_daily(pool, 5)
titles = [p["title"] for p in picked]
assert "nz gadget story" not in titles, titles
assert titles[0] == "nz hospital hack" and titles[1] == "au ai story", titles
assert len(picked) == 5, titles

print("test PASS: parser, cleaning, balanced pick, category, region, daily pick — all good")
