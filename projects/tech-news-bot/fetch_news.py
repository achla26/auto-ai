#!/usr/bin/env python3
"""Phase 2: real news RSS se lao, saaf karo, data/news.json banao.

Sirf Python standard library use hoti hai — koi pip install nahi, koi key nahi.
GitHub Actions isko roz chalayega (Phase 5). LLM story wala hissa Phase 3 hai:
abhi har kahani ki lines real khabar ke pehle saaf sentences hain.

Usage:
    python3 fetch_news.py [--limit 5] [--out data/news.json]
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

FEEDS = [
    # (naamu, RSS url, category)
    ("BleepingComputer", "https://www.bleepingcomputer.com/feed/", "cyber"),
    ("The Hacker News", "https://feeds.feedburner.com/TheHackersNews", "cyber"),
    ("TechCrunch", "https://techcrunch.com/feed/", "tech"),
    ("The Verge", "https://www.theverge.com/rss/index.xml", "gadget"),
]

UA = {"User-Agent": "Mozilla/5.0 (TechNewsBot Phase2; +https://github.com/achla26/auto-ai)"}
ATOM = "{http://www.w3.org/2005/Atom}"


def clean_text(raw: str) -> str:
    """HTML tags hatao, entities kholo, extra space saaf karo."""
    text = html.unescape(raw or "")
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def short_lines(text: str, max_lines: int = 4, max_chars: int = 180) -> list[str]:
    """Lambi khabar ko chhoti padhne wali lines me todo (sirf pehle sentences)."""
    text = clean_text(text)
    if not text:
        return []
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])", text)
    lines: list[str] = []
    for sent in sentences:
        sent = sent.strip()
        if len(sent) > max_chars:
            sent = sent[:max_chars].rsplit(" ", 1)[0].rstrip(".,") + "…"
        if sent:
            lines.append(sent)
        if len(lines) >= max_lines:
            break
    return lines


def parse_published(raw: str) -> datetime | None:
    raw = (raw or "").strip()
    if not raw:
        return None
    try:  # RSS pubDate: RFC 822
        dt = parsedate_to_datetime(raw)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except Exception:
        pass
    try:  # Atom updated: ISO 8601
        return datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except Exception:
        return None


def _text(el, tag: str) -> str:
    child = el.find(tag)
    return (child.text or "").strip() if child is not None and child.text else ""


def parse_feed(content: bytes, source: str, category: str) -> list[dict]:
    """RSS ya Atom feed ke bytes -> saaf khabar list. (Offline test isko use karta hai.)"""
    root = ET.fromstring(content)
    items: list[dict] = []

    rss_items = root.findall(".//item")
    if rss_items:  # RSS 2.0
        for it in rss_items:
            title = clean_text(_text(it, "title"))
            link = _text(it, "link")
            summary = _text(it, "description")
            published = _text(it, "pubDate")
            if title and link:
                items.append({"title": title, "link": link, "summary": summary,
                              "published": published, "source": source, "category": category})
        return items

    for entry in root.findall(f".//{ATOM}entry"):  # Atom
        title = clean_text(_text(entry, f"{ATOM}title"))
        link_el = entry.find(f"{ATOM}link[@rel='alternate']")
        if link_el is None:
            link_el = entry.find(f"{ATOM}link")
        link = (link_el.get("href") if link_el is not None else "") or ""
        summary = _text(entry, f"{ATOM}summary") or _text(entry, f"{ATOM}content")
        published = _text(entry, f"{ATOM}updated") or _text(entry, f"{ATOM}published")
        if title and link:
            items.append({"title": title, "link": link, "summary": summary,
                          "published": published, "source": source, "category": category})
    return items


def fetch_feed(url: str, source: str, category: str, timeout: int = 20) -> list[dict]:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 (trusted feed list)
        return parse_feed(resp.read(), source, category)


def dedupe(items: list[dict]) -> list[dict]:
    seen: set[str] = set()
    out: list[dict] = []
    for it in items:
        key = re.sub(r"[^a-z0-9]+", " ", it["title"].lower()).strip()
        if key and key not in seen:
            seen.add(key)
            out.append(it)
    return out


def pick_balanced(by_feed: list[list[dict]], limit: int) -> list[dict]:
    """Pehle har feed se 1, phir dusri — taaki mix balanced rahe."""
    picked: list[dict] = []
    idx = 0
    while len(picked) < limit:
        progressed = False
        for feed_items in by_feed:
            if idx < len(feed_items) and len(picked) < limit:
                picked.append(feed_items[idx])
                progressed = True
        if not progressed:
            break
        idx += 1
    return picked


def main() -> int:
    ap = argparse.ArgumentParser(description="RSS se real news lao aur news.json banao")
    ap.add_argument("--limit", type=int, default=5, help="kitni kahaniyan (default 5)")
    ap.add_argument("--out", default="", help="output file (default: data/news.json, is folder me)")
    args = ap.parse_args()

    by_feed: list[list[dict]] = []
    for source, url, category in FEEDS:
        try:
            items = fetch_feed(url, source, category)
            # Har feed ke andar nai khabar pehle
            items.sort(key=lambda x: parse_published(x["published"]) or datetime.min.replace(tzinfo=timezone.utc),
                       reverse=True)
            by_feed.append(items[:4])
            print(f"OK  {source}: {len(items)} khabar mili")
        except Exception as exc:  # ek feed down ho toh baaki chalte rahen
            by_feed.append([])
            print(f"FAIL {source}: {exc}", file=sys.stderr)

    stories_raw = dedupe(pick_balanced(by_feed, args.limit))
    if not stories_raw:
        print("Koi khabar nahi mili — purani news.json nahi badli jayegi.", file=sys.stderr)
        return 1

    stories = []
    for it in stories_raw:
        lines = short_lines(it["summary"]) or short_lines(it["title"])
        stories.append({
            "title": it["title"],
            "source": it["source"],
            "category": it["category"],
            "link": it["link"],
            "published": it["published"],
            "lines": lines,
            "words": [],  # Phase 3 (LLM) me ayega
        })

    out_path = Path(args.out) if args.out else Path(__file__).resolve().parent / "data" / "news.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "note": "Phase 2 test: real RSS khabar, bina LLM. Story wala rewrite Phase 3 me ayega.",
        "stories": stories,
    }
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Ho gaya: {len(stories)} kahaniyan -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
