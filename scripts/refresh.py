#!/usr/bin/env python3
"""Refresh the S&P 500 constituents dataset from Wikipedia.

Fetches the "List of S&P 500 companies" page, parses the main constituents
table (id="constituents"), and regenerates data/sp500.csv and
data/sp500.jsonl. Standard library only.

Fields are copied verbatim from the source table. Where the source has no
value, the field is left empty -- nothing is inferred or fabricated.

Usage:
    python3 scripts/refresh.py
"""

import csv
import io
import json
import os
import sys
import urllib.request
from html.parser import HTMLParser

WIKI_URL = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
USER_AGENT = "sp500-constituents-dataset refresh (https://github.com/Ezra-Zhao/sp500-constituents-dataset)"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "data", "sp500.csv")
JSONL_PATH = os.path.join(ROOT, "data", "sp500.jsonl")

FIELDS = [
    "symbol",
    "company",
    "gics_sector",
    "gics_sub_industry",
    "headquarters",
    "cik",
    "date_added",
]

# Column order in the Wikipedia constituents table:
# Symbol | Security | GICS Sector | GICS Sub-Industry | Headquarters Location
# | Date added | CIK | Founded
COLMAP = {
    0: "symbol",
    1: "company",
    2: "gics_sector",
    3: "gics_sub_industry",
    4: "headquarters",
    5: "date_added",
    6: "cik",
}


class ConstituentsParser(HTMLParser):
    """Extract rows from the <table id="constituents"> wikitable."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_table = False
        self.table_depth = 0
        self.in_row = False
        self.in_cell = False
        self.in_sup = False
        self.current_row = []
        self.current_cell = []
        self.rows = []

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "table":
            if not self.in_table and attr.get("id") == "constituents":
                self.in_table = True
                self.table_depth = 1
            elif self.in_table:
                self.table_depth += 1
            return
        if not self.in_table:
            return
        if tag == "tr":
            self.in_row = True
            self.current_row = []
        elif tag in ("td", "th") and self.in_row:
            self.in_cell = True
            self.current_cell = []
        elif tag == "sup":
            self.in_sup = True
        elif tag == "br" and self.in_cell:
            self.current_cell.append(" ")

    def handle_endtag(self, tag):
        if tag == "table" and self.in_table:
            self.table_depth -= 1
            if self.table_depth == 0:
                self.in_table = False
            return
        if not self.in_table:
            return
        if tag == "tr" and self.in_row:
            self.in_row = False
            if self.current_row:
                self.rows.append(self.current_row)
        elif tag in ("td", "th") and self.in_cell:
            self.in_cell = False
            text = " ".join("".join(self.current_cell).split())
            self.current_row.append(text)
        elif tag == "sup":
            self.in_sup = False

    def handle_data(self, data):
        if self.in_cell and not self.in_sup:
            self.current_cell.append(data)


def fetch_rows():
    req = urllib.request.Request(WIKI_URL, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        html = resp.read().decode("utf-8", errors="replace")
    parser = ConstituentsParser()
    parser.feed(html)
    rows = []
    for raw in parser.rows:
        if not raw or raw[0].strip().lower() == "symbol":
            continue  # header row
        if len(raw) < 7:
            continue  # not a data row of the constituents table
        rec = {f: "" for f in FIELDS}
        for idx, field in COLMAP.items():
            if idx < len(raw):
                rec[field] = raw[idx].strip()
        if rec["symbol"]:
            rows.append(rec)
    return rows


def load_existing():
    if not os.path.exists(JSONL_PATH):
        return {}
    out = {}
    with open(JSONL_PATH, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                rec = json.loads(line)
                out[rec["symbol"]] = rec
    return out


def main():
    new_rows = fetch_rows()
    if not new_rows:
        print("ERROR: parsed 0 rows from Wikipedia; leaving data untouched.", file=sys.stderr)
        return 1

    old = load_existing()
    new_by_symbol = {r["symbol"]: r for r in new_rows}
    added = sorted(set(new_by_symbol) - set(old))
    removed = sorted(set(old) - set(new_by_symbol))
    changed = sorted(
        s for s in set(old) & set(new_by_symbol) if old[s] != new_by_symbol[s]
    )

    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        for rec in new_rows:
            writer.writerow(rec)
    with open(JSONL_PATH, "w", encoding="utf-8") as fh:
        for rec in new_rows:
            fh.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"rows: {len(new_rows)}")
    print(f"added: {len(added)}" + (f" ({', '.join(added)})" if added else ""))
    print(f"removed: {len(removed)}" + (f" ({', '.join(removed)})" if removed else ""))
    print(f"changed: {len(changed)}" + (f" ({', '.join(changed)})" if changed else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
