#!/usr/bin/env python3
"""
Crawl a startup website, count total words and environment-dictionary words.

Usage:
    python3 word_count.py <url> <out_dir> [--max-pages N]
"""
import argparse
import json
import os
import re
import sys
import time
import unicodedata
from collections import Counter
from urllib.parse import urljoin, urlparse, urldefrag

import requests
from bs4 import BeautifulSoup
from langdetect import detect_langs, DetectorFactory

DetectorFactory.seed = 0

# Environment dictionary (CATA/LIWC) — from Master list "Dictionary" tab
RAW_DICT_EN = """
air, biofertilizer*, biogas*, carbon, climate, conservation,
conserve, conserved, conserves, conserving, contaminat*,
eco-activis*, eco-friendly, ecolog*, emission*, emit*,
energy, energy-efficien*, environment*, erod*, erosion,
externalit*, fertilis*, fertiliz*, greenlife, landscaping,
natural, pollut*, preserv*, purifi*, recharge*, re-charge*,
recycl*, salvag*, solar*, sustainability,
sustainable, toxic*, unpollut*, unspoil*, wast*, water*
"""

# Vietnamese mirror dictionary — phrase-level, no wildcards (VN is non-inflecting).
# Each line maps to one or more EN dict concepts.
RAW_DICT_VI = """
không khí, phân bón sinh học, phân hữu cơ, khí sinh học, biogas,
carbon, các-bon, khí hậu, bảo tồn, bảo vệ, gìn giữ,
ô nhiễm, nhiễm bẩn, nhiễm độc,
nhà hoạt động môi trường, thân thiện môi trường, thân thiện với môi trường,
sinh thái, hệ sinh thái,
phát thải, khí thải, lượng khí thải, không phát thải,
năng lượng, tiết kiệm năng lượng, hiệu quả năng lượng,
môi trường, xói mòn, ăn mòn,
ngoại tác, ngoại ứng, phân bón,
cuộc sống xanh, sống xanh, lối sống xanh,
tăng trưởng xanh, năng lượng xanh, kinh tế xanh,
phát triển xanh, công nghệ xanh, chuyển đổi xanh,
cảnh quan, tự nhiên, thiên nhiên,
giữ gìn, lọc nước, làm sạch, thanh lọc,
sạc lại, nạp lại, tái chế, tận thu,
mặt trời, năng lượng mặt trời, điện mặt trời, pin mặt trời,
bền vững, phát triển bền vững,
độc hại, chất độc, không ô nhiễm,
hoang sơ, nguyên sơ,
chất thải, rác thải, lãng phí, phế thải, rác, rác hữu cơ,
nước, nước sạch, nguồn nước
"""

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
HEADERS = {"User-Agent": UA, "Accept-Language": "en;q=0.9,vi;q=0.8,id;q=0.7"}
MUST_INCLUDE_HINTS = [
    "about", "sustainab", "impact", "mission", "esg", "environment",
    "responsib", "values", "ethic",
]
PRIORITY_HINTS = [
    "solution", "product", "service", "technology", "platform",
    "company", "what-we-do", "who-we-are", "approach", "vision",
    "industries", "use-case", "feature", "overview",
]
DEPRIORITIZE_HINTS = [
    "/blog/", "/news/", "/press/", "/media/", "/insights/",
    "/articles/", "/posts/", "/portfolio/", "/team/", "/people/",
    "/author/", "/category/", "/tag/", "/case-stud",
    "huong-dan", "/manual", "/guide", "/faq", "/help",
    "/instructions", "/docs/", "/documentation",
    "thanh-toan", "/payment", "/shipping", "van-chuyen",
    "/return", "/refund", "/warranty", "bao-hanh",
    "lien-he",
]
SKIP_HINTS = [
    "/login", "/signin", "/signup", "/register", "/cart", "/checkout",
    "/privacy", "/terms", "/cookie", "/legal", "/disclaimer",
    "/careers", "/career", "/jobs", "/contact",
    ".pdf", ".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg",
    ".zip", ".mp4", ".mp3", ".doc", ".docx",
    "/wp-admin", "/wp-login", "mailto:", "tel:",
    "javascript:",
]
SKIP_REGEX = re.compile(r"/(news|blog|press|media|insights|articles|posts|category|tag|author)/(page/?\d+|\d{4}/|.+/.+)", re.I)


def clean_text(s: str) -> str:
    """Strip soft hyphens, normalize unicode."""
    if not s:
        return ""
    s = s.replace("­", "").replace("​", "")
    s = unicodedata.normalize("NFKC", s)
    return s


def parse_dictionary(raw: str):
    """Return (exact_set, prefix_list) of cleaned, lowercased dictionary entries (English)."""
    cleaned = clean_text(raw)
    entries = [e.strip().lower() for e in re.split(r"[,\n]+", cleaned) if e.strip()]
    exact, prefix = set(), []
    for e in entries:
        if e.endswith("*"):
            prefix.append(e[:-1])
        else:
            exact.add(e)
    return exact, prefix


def parse_phrase_dict(raw: str):
    """Return list of unique lowercased phrases (Vietnamese)."""
    cleaned = clean_text(raw)
    entries = [e.strip().lower() for e in re.split(r"[,\n]+", cleaned) if e.strip()]
    seen, out = set(), []
    for e in entries:
        if e and e not in seen:
            seen.add(e)
            out.append(e)
    return out


# Optional VN word segmentation
try:
    from underthesea import word_tokenize as _vn_tokenize
    HAS_UNDERTHESEA = True
except Exception:
    HAS_UNDERTHESEA = False


def slugify(url: str) -> str:
    p = urlparse(url)
    path = p.path.strip("/").replace("/", "_") or "home"
    path = re.sub(r"[^a-zA-Z0-9_-]", "_", path)
    return path[:80]


def fetch(url: str, timeout: int = 10):
    try:
        # Tuple = (connect timeout, read timeout); fail fast on dead hosts.
        r = requests.get(url, headers=HEADERS, timeout=(5, timeout), allow_redirects=True)
        if r.status_code == 200 and "text/html" in r.headers.get("Content-Type", ""):
            return r.text, r.url
    except Exception as e:
        print(f"  [fetch fail] {url}: {str(e)[:120]}", file=sys.stderr)
    return None, url


def extract_text(html: str) -> str:
    soup = BeautifulSoup(html, "lxml")
    for tag in soup(["script", "style", "noscript", "nav", "footer", "header", "form"]):
        tag.decompose()
    text = soup.get_text(separator=" ", strip=True)
    return clean_text(text)


def is_skipped(url: str) -> bool:
    u = url.lower()
    if any(s in u for s in SKIP_HINTS):
        return True
    if SKIP_REGEX.search(u):
        return True
    return False


def is_must_include(url: str) -> bool:
    return any(h in url.lower() for h in MUST_INCLUDE_HINTS)


def normalize_url(url: str) -> str:
    """Canonicalize: lowercase scheme/host, strip default port, drop trailing slash, drop fragment."""
    p = urlparse(url)
    scheme = (p.scheme or "https").lower()
    if scheme == "http":
        scheme = "https"
    host = p.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = p.path or "/"
    if len(path) > 1 and path.endswith("/"):
        path = path.rstrip("/")
    norm = f"{scheme}://{host}{path}"
    if p.query:
        norm += f"?{p.query}"
    return norm


def same_domain(url: str, base_host: str) -> bool:
    host = urlparse(url).netloc.lower().replace("www.", "")
    return host == base_host.replace("www.", "")


def detect_languages_available(home_html: str, home_url: str):
    """Detect language alternates the site exposes.
    Returns dict like {'en': 'https://...', 'vi': 'https://...'} with primary first.
    Sources: <link rel='alternate' hreflang>, html lang attr, og:locale meta."""
    soup = BeautifulSoup(home_html, "lxml")
    langs = {}
    for link in soup.find_all("link", attrs={"rel": "alternate", "hreflang": True}):
        raw_lang = link.get("hreflang", "").lower()
        if raw_lang in ("x-default", "x", ""):
            continue
        lang = raw_lang.split("-")[0]
        href = link.get("href", "").strip()
        if lang and href:
            langs[lang] = urljoin(home_url, href)
    html_tag = soup.find("html")
    primary_lang = None
    if html_tag and html_tag.get("lang"):
        primary_lang = html_tag.get("lang", "").lower().split("-")[0]
        if primary_lang and primary_lang not in langs:
            langs[primary_lang] = home_url
    for m in soup.find_all("meta", property="og:locale:alternate"):
        lang = (m.get("content", "") or "").lower().split("_")[0]
        if lang and lang not in langs:
            langs[lang] = None
    if primary_lang and primary_lang in langs:
        primary = {primary_lang: langs.pop(primary_lang)}
        primary.update(langs)
        langs = primary
    return langs


def extract_links(html: str, page_url: str, base_host: str):
    """Return list of same-domain absolute URLs from this page."""
    soup = BeautifulSoup(html, "lxml")
    out = []
    for a in soup.find_all("a", href=True):
        href = a["href"].strip()
        if href.startswith(("mailto:", "tel:", "javascript:", "#")):
            continue
        full = urljoin(page_url, href)
        full, _ = urldefrag(full)
        if not same_domain(full, base_host):
            continue
        out.append(normalize_url(full))
    return out


def priority_score(url: str, homepage_linked: set = None) -> int:
    """Lower score = higher priority.
    0 = must-include, 1 = homepage-linked priority hint, 2 = homepage-linked,
    3 = priority hint, 4 = other, 5 = deprioritized (blog/team/portfolio).
    Deprioritized paths override must-include — a /blog/about-us is still a blog post."""
    u = url.lower()
    if any(h in u for h in DEPRIORITIZE_HINTS):
        return 5
    if is_must_include(url):
        return 0
    is_priority = any(h in u for h in PRIORITY_HINTS)
    is_home_linked = homepage_linked and url in homepage_linked
    if is_home_linked and is_priority:
        return 1
    if is_home_linked:
        return 2
    if is_priority:
        return 3
    return 4


def fetch_sitemap_urls(base_url: str, base_host: str):
    """Try /sitemap.xml and return list of URLs. Empty list if none.
    Caps nested-sitemap fetches at 3 to avoid hangs on hostile sitemap indexes."""
    candidates = ["/sitemap.xml", "/sitemap_index.xml", "/sitemap-index.xml"]
    urls = []
    MAX_NESTED = 3
    for path in candidates:
        try:
            r = requests.get(urljoin(base_url, path), headers=HEADERS, timeout=10)
            if r.status_code != 200 or "<urlset" not in r.text and "<sitemapindex" not in r.text:
                continue
            locs = re.findall(r"<loc>\s*([^<]+?)\s*</loc>", r.text)
            nested_done = 0
            for loc in locs:
                if loc.endswith(".xml"):
                    if nested_done >= MAX_NESTED:
                        continue
                    nested_done += 1
                    try:
                        rr = requests.get(loc, headers=HEADERS, timeout=8)
                        if rr.status_code == 200:
                            urls.extend(re.findall(r"<loc>\s*([^<]+?)\s*</loc>", rr.text))
                    except Exception:
                        pass
                else:
                    urls.append(loc)
            if urls:
                break
        except Exception:
            continue
    # Filter to same domain, deduplicate
    seen = set()
    out = []
    for u in urls:
        if not same_domain(u, base_host) or is_skipped(u):
            continue
        nu = normalize_url(u)
        if nu in seen:
            continue
        seen.add(nu)
        out.append(nu)
    return out


def select_pages_recursive(start_url: str, home_html: str, base_host: str, max_pages: int,
                            extra_pool: list = None):
    """BFS from homepage, following priority links first. extra_pool: candidate URLs (e.g. from sitemap)."""
    selected = [start_url]
    seen = {start_url}
    homepage_links = set()
    for link in extract_links(home_html, start_url, base_host):
        if is_skipped(link):
            continue
        homepage_links.add(link)

    score = lambda u: priority_score(u, homepage_links)

    queue = []
    for link in homepage_links:
        if link in seen:
            continue
        seen.add(link)
        queue.append(link)
    if extra_pool:
        for link in extra_pool:
            if link in seen or is_skipped(link):
                continue
            seen.add(link)
            queue.append(link)
    queue.sort(key=score)

    fetched_html = {start_url: home_html}
    while queue and len(selected) < max_pages:
        url = queue.pop(0)
        selected.append(url)
        if len(selected) < max_pages:
            html, _ = fetch(url)
            time.sleep(0.3)
            if html:
                fetched_html[url] = html
                for link in extract_links(html, url, base_host):
                    if link in seen or is_skipped(link):
                        continue
                    seen.add(link)
                    queue.append(link)
                queue.sort(key=score)
    return selected, fetched_html


def tokenize_en(text: str):
    """Lowercase, keep alphanumerics + internal hyphens. Returns list of tokens."""
    text = text.lower()
    return re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text)


def tokenize_vi(text: str):
    """Vietnamese word segmentation via underthesea, fallback to whitespace splitting."""
    if HAS_UNDERTHESEA:
        toks = _vn_tokenize(text)
        return [t.lower().strip() for t in toks if t.strip() and any(c.isalnum() for c in t)]
    return [t for t in re.split(r"\s+", text.lower()) if t and any(c.isalnum() for c in t)]


def count_env_en(tokens, exact, prefix):
    """English: token-level matching with stem prefixes."""
    hits = Counter()
    for tok in tokens:
        if tok in exact:
            hits[tok] += 1
            continue
        for p in prefix:
            if tok.startswith(p) and len(tok) >= len(p):
                hits[tok] += 1
                break
    return hits


def count_env_vi(text, phrases):
    """Vietnamese: phrase substring matching with Unicode word boundaries.
    Sorts phrases longest-first and consumes matches to avoid double-counting overlaps
    (e.g., 'thân thiện môi trường' should count as 1, not also matching 'môi trường' inside)."""
    text_lower = text.lower()
    hits = Counter()
    # Build a mask to mark consumed character ranges
    consumed = [False] * len(text_lower)
    for phrase in sorted(phrases, key=len, reverse=True):
        pattern = r'(?<!\w)' + re.escape(phrase) + r'(?!\w)'
        for m in re.finditer(pattern, text_lower):
            start, end = m.start(), m.end()
            if any(consumed[start:end]):
                continue
            hits[phrase] += 1
            for i in range(start, end):
                consumed[i] = True
    return hits


def detect_lang(text: str) -> str:
    sample = text[:5000]
    if not sample.strip():
        return "unknown"
    try:
        langs = detect_langs(sample)
        if not langs:
            return "unknown"
        top = langs[0]
        if top.prob < 0.7 and len(langs) > 1:
            return "mixed"
        code = top.lang
        if code == "id":
            return "id"
        if code == "vi":
            return "vi"
        if code == "en":
            return "en"
        return code
    except Exception:
        return "unknown"


def process_site(start_url: str, out_dir: str, max_pages: int = 15, verbose: bool = True):
    """Crawl a single site, save outputs, return summary dict.
    Designed for in-process batch calls (so heavy deps like underthesea import only once)."""
    if not start_url.startswith("http"):
        start_url = "https://" + start_url
    out_dir = os.path.expanduser(out_dir)
    pages_dir = os.path.join(out_dir, "pages")
    os.makedirs(pages_dir, exist_ok=True)

    en_exact, en_prefix = parse_dictionary(RAW_DICT_EN)
    vi_phrases = parse_phrase_dict(RAW_DICT_VI)

    log = (lambda *a, **kw: print(*a, file=sys.stderr, **kw)) if verbose else (lambda *a, **kw: None)

    log(f"[1/4] Fetching homepage: {start_url}")
    home_html, final_home = fetch(start_url)
    if not home_html:
        summary = {"company_url": start_url, "crawl_status": "fail",
                   "reason": "homepage unreachable", "pages_crawled": 0,
                   "language_detected": "unknown", "languages_available": {},
                   "translated": 0, "total_word_count": 0, "env_word_count": 0,
                   "env_orientation_raw": "0.00%", "env_hits_breakdown": {}, "pages": []}
        with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        return summary

    final_home = normalize_url(final_home)
    base_host = urlparse(final_home).netloc.lower()

    languages_available = detect_languages_available(home_html, final_home)
    if languages_available:
        log(f"  languages exposed: {list(languages_available.keys())}")

    sitemap_urls = fetch_sitemap_urls(final_home, base_host)
    sitemap_urls = [u for u in sitemap_urls if u != final_home]
    discovery_method = "homepage-bfs" + (f" + sitemap pool ({len(sitemap_urls)} URLs)" if sitemap_urls else "")

    crawl_targets, fetched_html = select_pages_recursive(
        final_home, home_html, base_host, max_pages, extra_pool=sitemap_urls
    )

    log(f"[2/4] Crawling {len(crawl_targets)} pages (discovery: {discovery_method})")
    pages = []
    fail_count = 0
    consecutive_fails = 0
    for i, url in enumerate(crawl_targets, 1):
        if url in fetched_html:
            html = fetched_html[url]
        else:
            html, _ = fetch(url)
            time.sleep(0.2)
        if not html:
            fail_count += 1
            consecutive_fails += 1
            pages.append({"url": url, "status": "fail", "text": "", "tokens": 0, "env_hits": {}})
            if consecutive_fails >= 3:
                log(f"  early-exit: 3 consecutive fetch failures, skipping remaining pages")
                break
            continue
        consecutive_fails = 0
        slug = slugify(url) or f"page_{i}"
        with open(os.path.join(pages_dir, f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(html)
        text = extract_text(html)
        with open(os.path.join(pages_dir, f"{slug}.txt"), "w", encoding="utf-8") as f:
            f.write(text)
        page_lang = detect_lang(text)
        if page_lang == "vi":
            toks = tokenize_vi(text)
            hits = count_env_vi(text, vi_phrases)
            dict_used = "vi"
        elif page_lang == "mixed":
            toks_en = tokenize_en(text)
            toks_vi = tokenize_vi(text)
            toks = toks_vi if HAS_UNDERTHESEA else toks_en
            hits_en = count_env_en(toks_en, en_exact, en_prefix)
            hits_vi = count_env_vi(text, vi_phrases)
            hits = hits_en + hits_vi
            dict_used = "en+vi"
        else:
            toks = tokenize_en(text)
            hits = count_env_en(toks, en_exact, en_prefix)
            dict_used = "en"
        pages.append({
            "url": url, "slug": slug, "status": "success",
            "char_count": len(text), "tokens": len(toks),
            "page_lang": page_lang, "dict_used": dict_used,
            "env_hits": dict(hits),
        })
        log(f"  ok [{i}] {url} → {len(toks)} tokens, {sum(hits.values())} env hits ({dict_used})")

    successful = [p for p in pages if p["status"] == "success"]
    if not successful:
        crawl_status = "fail"
    elif fail_count > 0:
        crawl_status = "partial"
    else:
        crawl_status = "success"

    all_text = "\n".join(open(os.path.join(pages_dir, f"{p['slug']}.txt"), encoding="utf-8").read()
                        for p in successful)
    lang = detect_lang(all_text)
    total_tokens = sum(p["tokens"] for p in successful)
    env_total = Counter()
    for p in successful:
        env_total.update(p["env_hits"])
    env_count = sum(env_total.values())
    pct = (env_count / total_tokens * 100) if total_tokens else 0

    summary = {
        "company_url": start_url,
        "crawl_status": crawl_status,
        "pages_crawled": len(successful),
        "language_detected": lang,
        "languages_available": languages_available,
        "translated": 0,
        "total_word_count": total_tokens,
        "env_word_count": env_count,
        "env_orientation_raw": f"{pct:.2f}%",
        "env_hits_breakdown": dict(env_total),
        "pages": [{"url": p["url"], "lang": p.get("page_lang", "?"),
                   "dict_used": p.get("dict_used", "?"),
                   "tokens": p["tokens"],
                   "env_hits_count": sum(p["env_hits"].values()),
                   "env_hits_breakdown": p["env_hits"]}
                  for p in pages],
    }

    log(f"[3/4] Writing summary.json")
    with open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    try:
        log(f"[4/4] Writing report.md")
        write_report(out_dir, summary, en_exact, en_prefix)
    except Exception as e:
        log(f"  warn: report.md generation failed: {e}")

    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("out_dir")
    ap.add_argument("--max-pages", type=int, default=15)
    args = ap.parse_args()
    summary = process_site(args.url, args.out_dir, max_pages=args.max_pages, verbose=True)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def write_report(out_dir, s, exact, prefix):
    lines = []
    lines.append(f"# Word Count Report: {s['company_url']}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- **crawl_status:** {s['crawl_status']}")
    lines.append(f"- **pages_crawled:** {s['pages_crawled']}")
    lines.append(f"- **language_detected:** {s['language_detected']}")
    la = s.get("languages_available") or {}
    if la:
        lines.append(f"- **languages_available:** {', '.join(la.keys())} (primary: `{list(la.keys())[0]}`)")
    else:
        lines.append("- **languages_available:** _not declared by site_")
    lines.append(f"- **translated:** {s['translated']}")
    lines.append(f"- **total_word_count:** {s['total_word_count']:,}")
    lines.append(f"- **env_word_count:** {s['env_word_count']}")
    lines.append(f"- **env_orientation_raw:** {s['env_orientation_raw']}")
    lines.append("")
    if la:
        lines.append("## Multi-language alternates declared by site")
        lines.append("")
        for lang, url in la.items():
            url_disp = f"[{url}]({url})" if url else "_(location unknown)_"
            lines.append(f"- `{lang}` → {url_disp}")
        lines.append("")
    lines.append("## Sources cited (pages crawled)")
    lines.append("")
    for i, p in enumerate(s["pages"], 1):
        kws = p.get("env_hits_breakdown") or {}
        if kws:
            kw_str = ", ".join(f"`{k}`×{v}" for k, v in sorted(kws.items(), key=lambda x: -x[1]))
            kw_str = f" — keywords: {kw_str}"
        else:
            kw_str = ""
        lines.append(f"{i}. [{p['url']}]({p['url']}) — `{p.get('lang','?')}`, {p['tokens']:,} tokens, "
                     f"{p.get('env_hits_count', 0)} env hits{kw_str}")
    lines.append("")
    lines.append("## Env-word breakdown (matched, in original language)")
    lines.append("")
    if s["env_hits_breakdown"]:
        for tok, n in sorted(s["env_hits_breakdown"].items(), key=lambda x: -x[1]):
            lines.append(f"- `{tok}` × {n}")
    else:
        lines.append("_No environmental keywords detected._")
    lines.append("")
    lines.append("## Dictionaries used")
    lines.append("")
    lines.append("**English (CATA/LIWC)** — exact terms and stem prefixes (`*` = wildcard):")
    lines.append("")
    lines.append("```")
    lines.append(", ".join(sorted(exact)) + ",")
    lines.append(", ".join(sorted(p + "*" for p in prefix)))
    lines.append("```")
    lines.append("")
    vi_phrases = parse_phrase_dict(RAW_DICT_VI)
    lines.append("**Vietnamese (mirror)** — phrase-level entries, kept verbatim in original Vietnamese:")
    lines.append("")
    lines.append("```")
    lines.append(", ".join(vi_phrases))
    lines.append("```")
    lines.append("")
    lines.append("## Methodology")
    lines.append("")
    lines.append("- Crawler: requests + BeautifulSoup, default max 15 pages, same-domain internal links only.")
    lines.append("- Page selection: try `/sitemap.xml` first; if absent, BFS from homepage. Both prioritize URL hints (about, sustainability, impact, mission, products, etc.).")
    lines.append("- Skipped paths: `/privacy`, `/terms`, `/cookie`, `/legal`, `/careers`, `/contact`, paginated `/news/page/N` and `/blog/YYYY/`, plus binary file extensions.")
    lines.append("- Text extraction: strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`, then collapse whitespace.")
    lines.append("- Tokenization: lowercase, regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).")
    lines.append("- Language detection: `langdetect` on first 5,000 chars of combined text. `mixed` if top language confidence < 0.7.")
    lines.append(f"- English dictionary: {len(exact)} exact terms + {len(prefix)} stem prefixes (sourced from Master list → Dictionary tab).")
    lines.append(f"- Vietnamese dictionary: ~{len(parse_phrase_dict(RAW_DICT_VI))} phrase-level entries (mirror of EN dict).")
    lines.append("- Per-page language detection (`langdetect`); pages tagged `vi` use VN dict, `en` use EN dict, `mixed` use both.")
    lines.append("- VN word segmentation: `underthesea` (proper word boundaries for multi-syllable words like `môi trường`).")
    lines.append("- EN env match: token == exact entry, OR token starts with a stem prefix (e.g., `pollut*` matches `pollution`).")
    lines.append("- VN env match: phrase substring with Unicode word boundaries; longest-first to avoid double-counting overlaps.")
    lines.append("- Soft hyphens (U+00AD) and zero-width spaces stripped from both source text and dictionary.")
    lines.append("")
    with open(os.path.join(out_dir, "report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    main()
