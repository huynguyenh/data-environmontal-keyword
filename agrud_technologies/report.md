# Word Count Report: https://www.marketanalyst.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,961
- **env_word_count:** 8
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://agrudtech.com/](https://agrudtech.com/)

## Sources cited (pages crawled)

1. [https://agrudtech.com/](https://agrudtech.com/) — `en`, 826 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
2. [https://agrudtech.com/about-us](https://agrudtech.com/about-us) — `en`, 374 tokens, 4 env hits — keywords: `environment`×2, `sustainable`×1, `air`×1
3. [https://agrudtech.com/products/rmapp](https://agrudtech.com/products/rmapp) — `en`, 412 tokens, 0 env hits
4. [https://agrudtech.com/features/personalization](https://agrudtech.com/features/personalization) — `en`, 326 tokens, 0 env hits
5. [https://agrudtech.com/features/content-generation](https://agrudtech.com/features/content-generation) — `en`, 427 tokens, 2 env hits — keywords: `natural`×2
6. [https://agrudtech.com/features/data-aggregation](https://agrudtech.com/features/data-aggregation) — `en`, 504 tokens, 0 env hits
7. [https://agrudtech.com/features/customized-frontend](https://agrudtech.com/features/customized-frontend) — `en`, 414 tokens, 0 env hits
8. [https://agrudtech.com/products/clientapp](https://agrudtech.com/products/clientapp) — `en`, 519 tokens, 0 env hits
9. [https://agrudtech.com/products/leadgen](https://agrudtech.com/products/leadgen) — `en`, 338 tokens, 0 env hits
10. [https://agrudtech.com/why-is-it-moving-india](https://agrudtech.com/why-is-it-moving-india) — `en`, 122 tokens, 0 env hits
11. [https://agrudtech.com/tools/universal-global-search](https://agrudtech.com/tools/universal-global-search) — `en`, 471 tokens, 0 env hits
12. [https://agrudtech.com/tools/screener](https://agrudtech.com/tools/screener) — `en`, 304 tokens, 0 env hits
13. [https://agrudtech.com/tools/compare](https://agrudtech.com/tools/compare) — `en`, 260 tokens, 0 env hits
14. [https://agrudtech.com/tools/chart](https://agrudtech.com/tools/chart) — `en`, 387 tokens, 0 env hits
15. [https://agrudtech.com/tools/sip-calculator](https://agrudtech.com/tools/sip-calculator) — `en`, 277 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `natural` × 2
- `environments` × 1
- `sustainable` × 1
- `air` × 1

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
