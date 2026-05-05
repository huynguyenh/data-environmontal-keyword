# Word Count Report: https://www.openmarkets.com.au

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,322
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://openmarkets.com.au/](https://openmarkets.com.au/)

## Sources cited (pages crawled)

1. [https://openmarkets.com.au/](https://openmarkets.com.au/) — `en`, 1,316 tokens, 1 env hits — keywords: `environment`×1
2. [https://openmarkets.com.au/about/defi](https://openmarkets.com.au/about/defi) — `en`, 648 tokens, 2 env hits — keywords: `environment`×2
3. [https://openmarkets.com.au/about](https://openmarkets.com.au/about) — `en`, 857 tokens, 0 env hits
4. [https://openmarkets.com.au/solutions](https://openmarkets.com.au/solutions) — `en`, 713 tokens, 0 env hits
5. [https://openmarkets.com.au/brokerage-services](https://openmarkets.com.au/brokerage-services) — `en`, 521 tokens, 0 env hits
6. [https://openmarkets.com.au/corporate-governance](https://openmarkets.com.au/corporate-governance) — `en`, 770 tokens, 0 env hits
7. [https://openmarkets.com.au/risk-management](https://openmarkets.com.au/risk-management) — `en`, 549 tokens, 1 env hits — keywords: `environment`×1
8. [https://openmarkets.com.au/fintech-companies](https://openmarkets.com.au/fintech-companies) — `en`, 932 tokens, 0 env hits
9. [https://openmarkets.com.au/retail](https://openmarkets.com.au/retail) — `en`, 1,102 tokens, 0 env hits
10. [https://openmarkets.com.au/news](https://openmarkets.com.au/news) — `en`, 1,141 tokens, 0 env hits
11. [https://openmarkets.com.au/trading-terminal](https://openmarkets.com.au/trading-terminal) — `en`, 683 tokens, 0 env hits
12. [https://openmarkets.com.au/financial-advisers-wealth-managers](https://openmarkets.com.au/financial-advisers-wealth-managers) — `en`, 462 tokens, 0 env hits
13. [https://openmarkets.com.au/execution](https://openmarkets.com.au/execution) — `en`, 521 tokens, 0 env hits
14. [https://openmarkets.com.au/wealth-management-saas](https://openmarkets.com.au/wealth-management-saas) — `en`, 475 tokens, 0 env hits
15. [https://openmarkets.com.au/pw-car](https://openmarkets.com.au/pw-car) — `en`, 632 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 4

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
