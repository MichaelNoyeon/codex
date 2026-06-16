#!/usr/bin/env python3
"""Extract public WeChat article metadata and readable text as JSON."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser

import requests


class ArticleBodyParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.active = False
        self.depth = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if not self.active and attributes.get("id") == "js_content":
            self.active = True
            self.depth = 1
            return
        if self.active:
            self.depth += 1
            if tag in {"br", "div", "h1", "h2", "h3", "li", "p", "section"}:
                self.parts.append("\n")

    def handle_endtag(self, tag: str) -> None:
        if not self.active:
            return
        self.depth -= 1
        if self.depth == 0:
            self.active = False
        elif tag in {"div", "h1", "h2", "h3", "li", "p", "section"}:
            self.parts.append("\n")

    def handle_data(self, data: str) -> None:
        if self.active:
            self.parts.append(data)


def first_match(source: str, patterns: list[str]) -> str | None:
    for pattern in patterns:
        match = re.search(pattern, source, re.DOTALL)
        if match:
            value = re.sub(r"<[^>]+>", "", html.unescape(match.group(1)))
            return value.strip()
    return None


def normalize_text(value: str) -> str:
    value = html.unescape(value)
    value = re.sub(r"[ \t\r\f\v]+", " ", value)
    value = re.sub(r"\n\s*\n+", "\n", value)
    return value.strip()


def extract(url: str) -> dict[str, object]:
    response = requests.get(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/124 Safari/537.36"
            ),
            "Accept-Language": "zh-CN,zh;q=0.9",
        },
        timeout=45,
    )
    response.raise_for_status()
    source = response.text

    parser = ArticleBodyParser()
    parser.feed(source)
    text = normalize_text("".join(parser.parts))

    return {
        "url": response.url,
        "title": first_match(
            source,
            [
                r'<h1[^>]*class="rich_media_title[^>]*>(.*?)</h1>',
                r'property="og:title" content="(.*?)"',
            ],
        ),
        "author": first_match(source, [r'id="js_author_name"[^>]*>(.*?)</span>']),
        "account": first_match(source, [r'id="js_name"[^>]*>(.*?)</a>']),
        "published_at": first_match(
            source,
            [
                r"var createTime = [\"'](.*?)[\"']",
                r"var ct = [\"'](.*?)[\"']",
            ],
        ),
        "text": text,
        "character_count": len(text),
        "extraction_status": "complete" if text else "metadata_only",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("url", help="Public mp.weixin.qq.com article URL")
    args = parser.parse_args()
    try:
        print(json.dumps(extract(args.url), ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"url": args.url, "error": str(exc)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main())
