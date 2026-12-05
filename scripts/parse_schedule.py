#!/usr/bin/env python3
"""Parse the schedule table of a CS336 course page into JSON.

The official site is a static GitHub Pages repo
(https://github.com/stanford-cs336/stanford-cs336.github.io), included here as
the submodule official/website. Usage:

    python3 scripts/parse_schedule.py official/website/index.html > data/schedule-2026.json
    python3 scripts/parse_schedule.py official/website/spring2025/index.html > data/schedule-2025.json

Rows that are commented out in the HTML are ignored. Relative links are
resolved against https://cs336.stanford.edu/.
"""
import json
import re
import sys
from html.parser import HTMLParser
from urllib.parse import urljoin

BASE = "https://cs336.stanford.edu/"


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class ScheduleParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_schedule = False
        self.depth = 0  # div depth inside the schedule section
        self.in_tbody = False
        self.row = None
        self.cell = None
        self.link = None
        self.rows = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "div" and attrs.get("id") == "schedule":
            self.in_schedule, self.depth = True, 0
        if not self.in_schedule:
            return
        if tag == "div":
            self.depth += 1
        elif tag == "tbody":
            self.in_tbody = True
        elif tag == "tr" and self.in_tbody:
            self.row = []
        elif tag == "td" and self.row is not None:
            self.cell = {"text": "", "links": []}
        elif tag == "a" and self.cell is not None and attrs.get("href"):
            self.link = {"text": "", "url": urljoin(BASE, attrs["href"])}
        elif tag == "br" and self.cell is not None:
            self.cell["text"] += " "

    def handle_endtag(self, tag):
        if not self.in_schedule:
            return
        if tag == "div":
            self.depth -= 1
            if self.depth <= 0:
                self.in_schedule = False
        elif tag == "tbody":
            self.in_tbody = False
        elif tag == "a" and self.link is not None:
            self.link["text"] = clean(self.link["text"])
            self.cell["links"].append(self.link)
            self.link = None
        elif tag == "td" and self.cell is not None:
            self.cell["text"] = clean(self.cell["text"])
            self.row.append(self.cell)
            self.cell = None
        elif tag == "tr" and self.row is not None:
            if self.row:
                self.rows.append(self.row)
            self.row = None

    def handle_data(self, data):
        if self.cell is not None:
            self.cell["text"] += data
        if self.link is not None:
            self.link["text"] += data


def main(path: str) -> None:
    parser = ScheduleParser()
    with open(path, encoding="utf-8") as f:
        parser.feed(f.read())
    out = []
    for cells in parser.rows:
        cells = cells + [{"text": "", "links": []}] * (5 - len(cells))
        num, date, desc, materials, deadlines = cells[:5]
        out.append({
            "num": num["text"],
            "date": date["text"],
            "topic": desc["text"],
            "topic_links": desc["links"],
            "materials": materials["links"],
            "materials_text": materials["text"],
            "deadlines": deadlines["text"],
            "deadline_links": deadlines["links"],
        })
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
