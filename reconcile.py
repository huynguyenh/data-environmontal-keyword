#!/usr/bin/env python3
"""Read summary.json files for any sheet rows still missing crawl_status; push them up."""
import json
import os
import re
import sys

import google.auth
from googleapiclient.discovery import build

SHEET_ID = "1W6SiYuQPpZGJn9xoNqQwC1yb33Vp2fIXxj-uzI1LHiE"
TAB = "Startup"
OUT_BASE = os.path.expanduser("~/Documents/nhuocnam/word_count")
SCOPES = ["https://www.googleapis.com/auth/spreadsheets",
          "https://www.googleapis.com/auth/drive"]


def slugify(name):
    s = re.sub(r"[^a-zA-Z0-9_-]+", "_", (name or "").lower()).strip("_")
    return s[:60] or "unknown"


def to_sheet_row(s):
    return [
        s.get("crawl_status", "fail"),
        s.get("pages_crawled", 0),
        s.get("language_detected", ""),
        s.get("translated", 0),
        f"{s.get('total_word_count', 0):,}" if s.get("total_word_count") else "0",
        s.get("env_word_count", 0),
        s.get("env_orientation_raw", "0.00%"),
    ]


creds, _ = google.auth.default(scopes=SCOPES)
svc = build("sheets", "v4", credentials=creds, cache_discovery=False)

res = svc.spreadsheets().values().get(spreadsheetId=SHEET_ID, range=f"{TAB}!A2:J").execute()
values = res.get("values", [])

batch = []
for i, v in enumerate(values, start=2):
    v = (v + [""] * 10)[:10]
    name, country, website, status = v[0].strip(), v[1].strip(), v[2].strip(), v[3].strip()
    if not name and not website:
        continue
    if status:  # already filled
        continue
    slug = slugify(name) if name else slugify(website)
    summary_path = os.path.join(OUT_BASE, slug, "summary.json")
    if not os.path.exists(summary_path):
        print(f"  row {i:4d} {name!r}: no summary.json on disk, skipping")
        continue
    try:
        with open(summary_path) as f:
            summary = json.load(f)
    except Exception as e:
        print(f"  row {i:4d}: failed to load {summary_path}: {e}")
        continue
    batch.append({"range": f"{TAB}!D{i}:J{i}", "values": [to_sheet_row(summary)]})
    print(f"  row {i:4d} {name!r:40s} → {summary.get('crawl_status')} {summary.get('env_word_count')}env")

if batch:
    svc.spreadsheets().values().batchUpdate(
        spreadsheetId=SHEET_ID,
        body={"valueInputOption": "USER_ENTERED", "data": batch}
    ).execute()
    print(f"\nFlushed {len(batch)} rows to sheet.")
else:
    print("Nothing to flush.")
