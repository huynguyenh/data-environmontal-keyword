# Environmental keyword data

Per-site word counts and environmental-keyword detection across **5,980 startups + investors** (Singapore, Vietnam, Indonesia and beyond), based on the CATA/LIWC environmental dictionary.

## What's in here

| Path | What |
|---|---|
| `<slug>/summary.json` | Machine-readable per-site results: crawl status, pages crawled, language detected, total word count, env word count, env%, per-keyword breakdown, per-page details. |
| `<slug>/report.md` | Human-readable per-site report with the same data plus methodology notes and the dictionary used. |
| `<slug>/pages/*.txt` | Cleaned text extracted from each crawled page (one file per URL). Useful for re-running analysis without re-crawling. |
| `word_count.py` | The crawler + word-count pipeline. Run on a single site: `python3 word_count.py <url> <out_dir>` |
| `batch_run.py` | Batch driver: reads a Google Sheet tab, runs `word_count.process_site()` per row in a thread pool, writes results back. |
| `reconcile.py` | Recovery: scans local `summary.json` files and pushes any unflushed rows back to the sheet. |
| `batch_run.log`, `batch_run_investor.log` | Full run logs for the Startup and Investor batches. |

Raw HTML pages were excluded from the repo to keep size reasonable (≈9 GB of raw HTML omitted; cleaned text retained).

## Methodology

For each site:

1. **Discover pages** — fetch homepage, then BFS internal links prioritizing `/about`, `/sustainability`, `/impact`, `/products`, `/solutions`, etc. De-prioritize blog posts, team bios, careers, T&C. Cap 15 pages per site (8 for the first Startup run).
2. **Extract text** — strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`. Save the cleaned text to `pages/*.txt`.
3. **Detect language** per page (`langdetect`) — `en`, `vi`, `id`, or `mixed`.
4. **Tokenize**:
   - English: lowercase + regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).
   - Vietnamese: `underthesea` segmentation (handles multi-syllable words like `môi trường`, `năng lượng`).
5. **Match against dictionaries**:
   - **English** (CATA/LIWC): 16 exact terms + 26 stem prefixes — `air`, `carbon`, `climate`, `pollut*`, `recycl*`, `solar*`, `sustainable`, `water*`, etc.
   - **Vietnamese mirror** (~72 phrase entries): `môi trường`, `bền vững`, `tái chế`, `năng lượng mặt trời`, `phát thải`, `ô nhiễm`, etc. Phrase substring match with Unicode word boundaries; longest-first to avoid double-counting overlaps.
6. **Compute metrics**:
   - `total_word_count` = total tokens after cleaning
   - `env_word_count` = tokens matching dictionary
   - `env_orientation_raw` = env / total (as a percentage)

Per-site `report.md` files include the full keyword breakdown (in the original language — VN keywords kept verbatim) and the URLs of every page crawled.

## Source dictionary

Mirrors the [CATA/LIWC environmental orientation lexicon](https://en.wikipedia.org/wiki/Linguistic_Inquiry_and_Word_Count). The Vietnamese version was hand-derived for direct phrase matching since VN has no inflection (no wildcards needed) but heavy multi-syllable phrase usage.

The exact dictionaries used appear at the bottom of every per-site `report.md`.

## Aggregate results

| Cohort | Sites | Success | Partial | Fail | Total words | Total env hits |
|---|---|---|---|---|---|---|
| Startups | 1,508 | 1,005 | 276 | 227 | 9,059,152 | 46,777 |
| Investors | 4,472 | 2,913 | 853 | 706 | 22,454,350 | 92,193 |
| **Combined** | **5,980** | **3,918** | **1,129** | **933** | **31,513,502** | **138,970** |

Failure modes (the ~16% fail rate): DNS-dead domains, expired/mismatched SSL certificates, JS-only SPAs that return empty bodies to a plain `requests` fetch, hostile sitemap.xml indexes (capped at 3 nested files to avoid hangs), connection timeouts.

## Reproducing the analysis

```bash
# Single site
python3 word_count.py https://example.com out_dir/

# Batch (reads from Google Sheet, writes back)
python3 batch_run.py --tab Startup --workers 8 --max-pages 15
python3 batch_run.py --tab Investor --workers 8 --max-pages 15
```

Dependencies: `requests`, `beautifulsoup4`, `lxml`, `langdetect`, `underthesea` (VN segmentation), `google-api-python-client`, `google-auth`.

## Notes / known limitations

- **`xanh` (green) was excluded** from the bare VN dictionary because it's also a color word; only eco-paired phrases (`sống xanh`, `tăng trưởng xanh`, `năng lượng xanh`, etc.) count.
- **The first Startup run capped at 8 pages**; later runs (and all Investor sites) used 15.
- **Multi-language sites** (`languages_available` field in summary.json): per-page language is detected; VN pages get the VN dictionary, EN pages get the EN dictionary, mixed pages get both.
- **Word count for VN sites** uses `underthesea` word segmentation (single conceptual words, e.g., `môi trường` = 1 word, not 2 syllables). This makes VN/EN totals comparable.
