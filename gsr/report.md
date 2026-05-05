# Word Count Report: https://www.gsr.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,954
- **env_word_count:** 2
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://gsr.io/](https://gsr.io/)

## Sources cited (pages crawled)

1. [https://gsr.io/](https://gsr.io/) — `en`, 555 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://gsr.io/about](https://gsr.io/about) — `en`, 11 tokens, 0 env hits
3. [https://gsr.io/services/otc-trading](https://gsr.io/services/otc-trading) — `en`, 807 tokens, 0 env hits
4. [https://gsr.io/services/trading-market-making](https://gsr.io/services/trading-market-making) — `en`, 600 tokens, 0 env hits
5. [https://gsr.io/insights](https://gsr.io/insights) — `en`, 223 tokens, 0 env hits
6. [https://gsr.io/our-team](https://gsr.io/our-team) — `en`, 263 tokens, 0 env hits
7. [https://gsr.io/gsr-website-terms-and-conditions](https://gsr.io/gsr-website-terms-and-conditions) — `en`, 2,638 tokens, 0 env hits
8. [https://gsr.io/insights?type=trading-commentary&query=&year=&page=1](https://gsr.io/insights?type=trading-commentary&query=&year=&page=1) — `en`, 223 tokens, 0 env hits
9. [https://gsr.io/complaints-notice](https://gsr.io/complaints-notice) — `en`, 418 tokens, 0 env hits
10. [https://gsr.io/insights?type=reports&query=&year=&page=1](https://gsr.io/insights?type=reports&query=&year=&page=1) — `en`, 223 tokens, 0 env hits
11. [https://gsr.io/regulatory-legal-notices](https://gsr.io/regulatory-legal-notices) — `en`, 849 tokens, 0 env hits
12. [https://gsr.io/gsr-website-acceptable-use-policy](https://gsr.io/gsr-website-acceptable-use-policy) — `en`, 1,820 tokens, 1 env hits — keywords: `environment`×1
13. [https://gsr.io/who-we-serve](https://gsr.io/who-we-serve) — `en`, 259 tokens, 0 env hits
14. [https://gsr.io/market-commentary](https://gsr.io/market-commentary) — `en`, 223 tokens, 0 env hits
15. [https://gsr.io/gsr-digital-llc-licensed-us-jurisdictions](https://gsr.io/gsr-digital-llc-licensed-us-jurisdictions) — `en`, 842 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `environment` × 1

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
