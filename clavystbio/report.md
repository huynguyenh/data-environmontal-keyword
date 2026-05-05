# Word Count Report: https://www.clavystbio.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,797
- **env_word_count:** 6
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://clavystbio.com/](https://clavystbio.com/)

## Sources cited (pages crawled)

1. [https://clavystbio.com/](https://clavystbio.com/) — `en`, 191 tokens, 0 env hits
2. [https://clavystbio.com/company](https://clavystbio.com/company) — `en`, 100 tokens, 0 env hits
3. [https://clavystbio.com/node-1](https://clavystbio.com/node-1) — `en`, 435 tokens, 1 env hits — keywords: `environment`×1
4. [https://clavystbio.com/mailing-list?s=popup](https://clavystbio.com/mailing-list?s=popup) — `en`, 35 tokens, 0 env hits
5. [https://clavystbio.com/people](https://clavystbio.com/people) — `en`, 269 tokens, 0 env hits
6. [https://clavystbio.com/press-releases](https://clavystbio.com/press-releases) — `en`, 212 tokens, 0 env hits
7. [https://clavystbio.com/mailing-list](https://clavystbio.com/mailing-list) — `en`, 35 tokens, 0 env hits
8. [https://clavystbio.com/insights](https://clavystbio.com/insights) — `en`, 328 tokens, 0 env hits
9. [https://clavystbio.com/portfolio](https://clavystbio.com/portfolio) — `en`, 1,387 tokens, 2 env hits — keywords: `preserve`×1, `environment`×1
10. [https://clavystbio.com/events](https://clavystbio.com/events) — `en`, 742 tokens, 0 env hits
11. [https://clavystbio.com/news](https://clavystbio.com/news) — `en`, 198 tokens, 0 env hits
12. [https://clavystbio.com/partnerships](https://clavystbio.com/partnerships) — `en`, 873 tokens, 0 env hits
13. [https://clavystbio.com/press-releases/cirrus-therapeutics-announces-strategic-expansion-to-singapore-and-other-key-updates-supporting-its-growth-as-a-leading-global-ocular-immunology-company?ref=](https://clavystbio.com/press-releases/cirrus-therapeutics-announces-strategic-expansion-to-singapore-and-other-key-updates-supporting-its-growth-as-a-leading-global-ocular-immunology-company?ref=) — `en`, 801 tokens, 3 env hits — keywords: `preserve`×2, `environment`×1
14. [https://clavystbio.com/cdn-cgi/l/email-protection](https://clavystbio.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
15. [https://clavystbio.com/press-releases/paratus-appoints-alicia-secor-as-president-and-chief-executive-officer-expands-leadership-team-to-support-next-phase-of-growth?ref=](https://clavystbio.com/press-releases/paratus-appoints-alicia-secor-as-president-and-chief-executive-officer-expands-leadership-team-to-support-next-phase-of-growth?ref=) — `en`, 1,191 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `preserve` × 3

## Dictionaries used

**English (CATA/LIWC)** — exact terms and stem prefixes (`*` = wildcard):

```
air, carbon, climate, conservation, conserve, conserved, conserves, conserving, eco-friendly, energy, erosion, greenlife, landscaping, natural, sustainability, sustainable,
biofertilizer*, biogas*, contaminat*, eco-activis*, ecolog*, emission*, emit*, energy-efficien*, environment*, erod*, externalit*, fertilis*, fertiliz*, pollut*, preserv*, purifi*, re-charge*, recharge*, recycl*, salvag*, solar*, toxic*, unpollut*, unspoil*, wast*, water*
```

**Vietnamese (mirror)** — phrase-level entries, kept verbatim in original Vietnamese:

```
không khí, phân bón sinh học, phân hữu cơ, khí sinh học, biogas, carbon, các-bon, khí hậu, bảo tồn, bảo vệ, gìn giữ, ô nhiễm, nhiễm bẩn, nhiễm độc, nhà hoạt động môi trường, thân thiện môi trường, thân thiện với môi trường, sinh thái, hệ sinh thái, phát thải, khí thải, lượng khí thải, không phát thải, năng lượng, tiết kiệm năng lượng, hiệu quả năng lượng, môi trường, xói mòn, ăn mòn, ngoại tác, ngoại ứng, phân bón, cuộc sống xanh, sống xanh, lối sống xanh, tăng trưởng xanh, năng lượng xanh, kinh tế xanh, phát triển xanh, công nghệ xanh, chuyển đổi xanh, cảnh quan, tự nhiên, thiên nhiên, giữ gìn, lọc nước, làm sạch, thanh lọc, sạc lại, nạp lại, tái chế, tận thu, mặt trời, năng lượng mặt trời, điện mặt trời, pin mặt trời, bền vững, phát triển bền vững, độc hại, chất độc, không ô nhiễm, hoang sơ, nguyên sơ, chất thải, rác thải, lãng phí, phế thải, rác, rác hữu cơ, nước, nước sạch, nguồn nước
```

## Methodology

- Crawler: requests + BeautifulSoup, default max 15 pages, same-domain internal links only.
- Page selection: try `/sitemap.xml` first; if absent, BFS from homepage. Both prioritize URL hints (about, sustainability, impact, mission, products, etc.).
- Skipped paths: `/privacy`, `/terms`, `/cookie`, `/legal`, `/careers`, `/contact`, paginated `/news/page/N` and `/blog/YYYY/`, plus binary file extensions.
- Text extraction: strip `<script>`, `<style>`, `<nav>`, `<footer>`, `<header>`, `<form>`, then collapse whitespace.
- Tokenization: lowercase, regex `[a-z0-9]+(?:-[a-z0-9]+)*` (preserves hyphenated tokens like `eco-friendly`).
- Language detection: `langdetect` on first 5,000 chars of combined text. `mixed` if top language confidence < 0.7.
- English dictionary: 16 exact terms + 26 stem prefixes (sourced from Master list → Dictionary tab).
- Vietnamese dictionary: ~72 phrase-level entries (mirror of EN dict).
- Per-page language detection (`langdetect`); pages tagged `vi` use VN dict, `en` use EN dict, `mixed` use both.
- VN word segmentation: `underthesea` (proper word boundaries for multi-syllable words like `môi trường`).
- EN env match: token == exact entry, OR token starts with a stem prefix (e.g., `pollut*` matches `pollution`).
- VN env match: phrase substring with Unicode word boundaries; longest-first to avoid double-counting overlaps.
- Soft hyphens (U+00AD) and zero-width spaces stripped from both source text and dictionary.
