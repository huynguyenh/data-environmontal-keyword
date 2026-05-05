#!/usr/bin/env python3
"""
Batch-process all startups from the Master list "Startup" tab and write
crawl results back to columns D-J.

Usage:
    python3 batch_run.py [--workers 8] [--limit 10] [--start-row 2] [--dry-run] [--force]

Behavior:
    - Reads rows from Startup tab (col A = name, B = country, C = website_url, D-J = output cols).
    - Skips rows that already have crawl_status filled (col D), unless --force.
    - Crawls each site in a thread pool. Each site's outputs go to
      ~/Documents/nhuocnam/word_count/<slug>/ (pages/, summary.json, report.md).
    - Flushes results to the sheet in batches of 25 rows.
    - Checkpoint state to ~/Documents/nhuocnam/word_count/_checkpoint.json so we can resume.
"""
import argparse
import json
import os
import re
import sys
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from threading import Lock

# Google Sheets imports (mirrors sheets.py from the gg-sheets skill)
import google.auth
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

sys.path.insert(0, os.path.dirname(__file__))
from word_count import process_site

SHEET_ID = "1W6SiYuQPpZGJn9xoNqQwC1yb33Vp2fIXxj-uzI1LHiE"
OUT_BASE = os.path.expanduser("~/Documents/nhuocnam/word_count")

# Per-tab schema: where to read inputs and write outputs.
TAB_SCHEMAS = {
    "Startup": {
        "read_range": "A2:J",
        "name_col": 0,
        "website_col": 2,
        "status_col": 3,
        "write_range_template": "Startup!D{row}:J{row}",
        "checkpoint_file": "_checkpoint.json",
    },
    "Investor": {
        "read_range": "A2:I",
        "name_col": 0,
        "website_col": 1,
        "status_col": 2,
        "write_range_template": "Investor!C{row}:I{row}",
        "checkpoint_file": "_checkpoint_investor.json",
    },
}
SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def get_sheets_service():
    creds, _ = google.auth.default(scopes=SCOPES)
    return build("sheets", "v4", credentials=creds, cache_discovery=False)


def slugify(name: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9_-]+", "_", (name or "").lower()).strip("_")
    return s[:60] or "unknown"


def read_rows(svc, schema) -> list:
    """Return list of dicts: {row, name, website, crawl_status}."""
    tab = schema["_tab"]
    res = svc.spreadsheets().values().get(
        spreadsheetId=SHEET_ID, range=f"{tab}!{schema['read_range']}"
    ).execute()
    values = res.get("values", [])
    rows = []
    for i, v in enumerate(values, start=2):
        v = (v + [""] * 12)[:12]
        name = v[schema["name_col"]].strip()
        website = v[schema["website_col"]].strip()
        crawl_status = v[schema["status_col"]].strip()
        if not name and not website:
            continue
        rows.append({
            "row": i, "name": name, "website": website,
            "crawl_status_existing": crawl_status,
        })
    return rows


def to_sheet_row(summary: dict) -> list:
    """Convert summary dict → 7-element row for cols D-J."""
    return [
        summary.get("crawl_status", "fail"),
        summary.get("pages_crawled", 0),
        summary.get("language_detected", ""),
        summary.get("translated", 0),
        f"{summary.get('total_word_count', 0):,}" if summary.get("total_word_count") else "0",
        summary.get("env_word_count", 0),
        summary.get("env_orientation_raw", "0.00%"),
    ]


def flush_to_sheet(svc, pending: dict, schema):
    """Write all pending row updates in one batchUpdate call. Returns # of rows written."""
    if not pending:
        return 0
    data = []
    for row_idx, summary in sorted(pending.items()):
        data.append({
            "range": schema["write_range_template"].format(row=row_idx),
            "values": [to_sheet_row(summary)],
        })
    body = {"valueInputOption": "USER_ENTERED", "data": data}
    svc.spreadsheets().values().batchUpdate(
        spreadsheetId=SHEET_ID, body=body
    ).execute()
    return len(data)


def load_checkpoint(path) -> set:
    if os.path.exists(path):
        try:
            with open(path) as f:
                return set(json.load(f).get("done_rows", []))
        except Exception:
            pass
    return set()


def save_checkpoint(path, done_rows: set):
    with open(path, "w") as f:
        json.dump({"done_rows": sorted(done_rows)}, f)


def crawl_one(row: dict, max_pages: int) -> tuple:
    """Returns (row_idx, summary). Catches all exceptions to a fail summary."""
    name = row["name"]
    website = row["website"]
    slug = slugify(name) if name else slugify(website)
    out_dir = os.path.join(OUT_BASE, slug)
    if not website:
        return row["row"], {
            "company_url": "", "crawl_status": "fail", "reason": "no website",
            "pages_crawled": 0, "language_detected": "",
            "translated": 0, "total_word_count": 0, "env_word_count": 0,
            "env_orientation_raw": "0.00%",
        }
    try:
        summary = process_site(website, out_dir, max_pages=max_pages, verbose=False)
        return row["row"], summary
    except Exception as e:
        traceback.print_exc(file=sys.stderr)
        return row["row"], {
            "company_url": website, "crawl_status": "fail", "reason": str(e)[:200],
            "pages_crawled": 0, "language_detected": "",
            "translated": 0, "total_word_count": 0, "env_word_count": 0,
            "env_orientation_raw": "0.00%",
        }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tab", default="Startup", choices=list(TAB_SCHEMAS.keys()))
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--max-pages", type=int, default=15)
    ap.add_argument("--limit", type=int, default=0, help="0 = no limit")
    ap.add_argument("--start-row", type=int, default=2)
    ap.add_argument("--end-row", type=int, default=0, help="0 = until end")
    ap.add_argument("--force", action="store_true",
                    help="Re-process rows that already have crawl_status set")
    ap.add_argument("--flush-every", type=int, default=15,
                    help="Flush results to sheet every N completions")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    os.makedirs(OUT_BASE, exist_ok=True)
    schema = dict(TAB_SCHEMAS[args.tab], _tab=args.tab)
    checkpoint_path = os.path.join(OUT_BASE, schema["checkpoint_file"])

    print(f"[1/4] Auth + read sheet (tab={args.tab})…")
    svc = get_sheets_service()
    rows = read_rows(svc, schema)
    print(f"      {len(rows)} non-empty rows in {args.tab}")

    # Filter
    if args.start_row > 2:
        rows = [r for r in rows if r["row"] >= args.start_row]
    if args.end_row > 0:
        rows = [r for r in rows if r["row"] <= args.end_row]
    if not args.force:
        rows = [r for r in rows if not r["crawl_status_existing"]]

    done_rows = load_checkpoint(checkpoint_path)
    rows = [r for r in rows if r["row"] not in done_rows]

    if args.limit > 0:
        rows = rows[: args.limit]

    if not rows:
        print("Nothing to process.")
        return

    print(f"[2/4] Will process {len(rows)} sites with {args.workers} workers, max_pages={args.max_pages}")
    if args.dry_run:
        for r in rows[:20]:
            print(f"  row {r['row']:4d}: {r['name']!r} → {r['website']!r}")
        if len(rows) > 20:
            print(f"  … and {len(rows) - 20} more")
        return

    pending = {}
    pending_lock = Lock()
    completed = 0
    started = time.time()

    def flush_safe():
        with pending_lock:
            to_flush = dict(pending)
            pending.clear()
        if not to_flush:
            return
        try:
            n = flush_to_sheet(svc, to_flush, schema)
            done_rows.update(to_flush.keys())
            save_checkpoint(checkpoint_path, done_rows)
            print(f"  → flushed {n} rows to sheet (total done: {len(done_rows)})")
        except HttpError as e:
            print(f"  ! sheet flush failed: {e}; will retry next flush")
            with pending_lock:
                pending.update(to_flush)

    print(f"[3/4] Crawling…")
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futures = {ex.submit(crawl_one, r, args.max_pages): r for r in rows}
        for fut in as_completed(futures):
            row_idx, summary = fut.result()
            r = futures[fut]
            completed += 1
            elapsed = time.time() - started
            rate = completed / elapsed if elapsed else 0
            eta_sec = (len(rows) - completed) / rate if rate else 0
            tag = summary.get("crawl_status", "?")
            print(f"  [{completed}/{len(rows)}] row {row_idx:4d} {r['name'][:35]!r:37s} "
                  f"→ {tag} ({summary.get('pages_crawled', 0)}p, {summary.get('env_word_count', 0)}env) "
                  f"| rate {rate:.2f}/s ETA {eta_sec/60:.1f}min")
            with pending_lock:
                pending[row_idx] = summary
                should_flush = len(pending) >= args.flush_every
            if should_flush:
                flush_safe()

    print(f"[4/4] Final flush")
    flush_safe()
    print(f"Done. {completed} rows in {time.time() - started:.1f}s")


if __name__ == "__main__":
    main()
