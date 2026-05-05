# Word Count Report: https://www.botmd.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,994
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://botmd.io/](https://botmd.io/)

## Sources cited (pages crawled)

1. [https://botmd.io/](https://botmd.io/) — `en`, 939 tokens, 0 env hits
2. [https://botmd.io/about](https://botmd.io/about) — `en`, 421 tokens, 0 env hits
3. [https://botmd.io/en/about](https://botmd.io/en/about) — `en`, 421 tokens, 0 env hits
4. [https://botmd.io/product](https://botmd.io/product) — `en`, 308 tokens, 0 env hits
5. [https://botmd.io/book](https://botmd.io/book) — `en`, 402 tokens, 0 env hits
6. [https://botmd.io/book?utm_source=blog&utm_medium=content&utm_campaign=footer-cta](https://botmd.io/book?utm_source=blog&utm_medium=content&utm_campaign=footer-cta) — `en`, 402 tokens, 0 env hits
7. [https://botmd.io/blog](https://botmd.io/blog) — `en`, 171 tokens, 0 env hits
8. [https://botmd.io/canvas](https://botmd.io/canvas) — `?`, 0 tokens, 0 env hits
9. [https://botmd.io/en/home](https://botmd.io/en/home) — `en`, 939 tokens, 0 env hits
10. [https://botmd.io/en/blog](https://botmd.io/en/blog) — `en`, 171 tokens, 0 env hits
11. [https://botmd.io/case-studies](https://botmd.io/case-studies) — `en`, 657 tokens, 0 env hits
12. [https://botmd.io/case-studies/home-healthlink-boost-conversion-rate](https://botmd.io/case-studies/home-healthlink-boost-conversion-rate) — `en`, 304 tokens, 0 env hits
13. [https://botmd.io/case-studies/picaso-hospital-engagement](https://botmd.io/case-studies/picaso-hospital-engagement) — `en`, 347 tokens, 1 env hits — keywords: `wasted`×1
14. [https://botmd.io/case-studies/missed-opportunities-revenue-boost](https://botmd.io/case-studies/missed-opportunities-revenue-boost) — `en`, 265 tokens, 0 env hits
15. [https://botmd.io/case-studies/wellness-center-scheduling](https://botmd.io/case-studies/wellness-center-scheduling) — `en`, 247 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `wasted` × 1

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
