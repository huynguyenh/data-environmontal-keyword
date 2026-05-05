# Word Count Report: https://www.globalinnovation.fund

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,980
- **env_word_count:** 44
- **env_orientation_raw:** 0.74%

## Multi-language alternates declared by site

- `en` → [https://globalinnovation.fund/](https://globalinnovation.fund/)

## Sources cited (pages crawled)

1. [https://globalinnovation.fund/](https://globalinnovation.fund/) — `en`, 417 tokens, 4 env hits — keywords: `sustainable`×2, `climate`×2
2. [https://globalinnovation.fund/what-we-do](https://globalinnovation.fund/what-we-do) — `en`, 715 tokens, 18 env hits — keywords: `climate`×18
3. [https://globalinnovation.fund/practical-impact-assessment](https://globalinnovation.fund/practical-impact-assessment) — `en`, 305 tokens, 0 env hits
4. [https://globalinnovation.fund/who-we-are](https://globalinnovation.fund/who-we-are) — `en`, 409 tokens, 1 env hits — keywords: `climate`×1
5. [https://globalinnovation.fund/learning-and-insights](https://globalinnovation.fund/learning-and-insights) — `en`, 380 tokens, 2 env hits — keywords: `environments`×1, `carbon`×1
6. [https://globalinnovation.fund/governance-and-policy-documents](https://globalinnovation.fund/governance-and-policy-documents) — `en`, 181 tokens, 1 env hits — keywords: `environmental`×1
7. [https://globalinnovation.fund/news](https://globalinnovation.fund/news) — `en`, 1,098 tokens, 13 env hits — keywords: `climate`×5, `carbon`×2, `air`×2, `pollution`×2, `sustainable`×1, `environmental`×1
8. [https://globalinnovation.fund/gif-growth-board](https://globalinnovation.fund/gif-growth-board) — `en`, 273 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://globalinnovation.fund/growth](https://globalinnovation.fund/growth) — `en`, 303 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://globalinnovation.fund/partnerships](https://globalinnovation.fund/partnerships) — `en`, 542 tokens, 0 env hits
11. [https://globalinnovation.fund/reporting-concerns](https://globalinnovation.fund/reporting-concerns) — `en`, 1,063 tokens, 1 env hits — keywords: `environment`×1
12. [https://globalinnovation.fund/investments](https://globalinnovation.fund/investments) — `en`, 215 tokens, 2 env hits — keywords: `water`×1, `energy`×1
13. [https://globalinnovation.fund/our-approach](https://globalinnovation.fund/our-approach) — `?`, 0 tokens, 0 env hits
14. [https://globalinnovation.fund/growth/partnerships-3](https://globalinnovation.fund/growth/partnerships-3) — `en`, 39 tokens, 0 env hits
15. [https://globalinnovation.fund/growth/gif-growth-board](https://globalinnovation.fund/growth/gif-growth-board) — `en`, 40 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 26
- `sustainable` × 4
- `carbon` × 3
- `environmental` × 2
- `air` × 2
- `pollution` × 2
- `environments` × 1
- `sustainability` × 1
- `environment` × 1
- `water` × 1
- `energy` × 1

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
