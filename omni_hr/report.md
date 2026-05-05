# Word Count Report: https://www.omnihr.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,491
- **env_word_count:** 20
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://omnihr.co/](https://omnihr.co/)

## Sources cited (pages crawled)

1. [https://omnihr.co/](https://omnihr.co/) — `en`, 1,666 tokens, 0 env hits
2. [https://omnihr.co/about-us](https://omnihr.co/about-us) — `en`, 281 tokens, 0 env hits
3. [https://omnihr.co/customer-stories/unravel-carbon-more-time-for-impact](https://omnihr.co/customer-stories/unravel-carbon-more-time-for-impact) — `en`, 871 tokens, 19 env hits — keywords: `carbon`×16, `climate`×2, `emissions`×1
4. [https://omnihr.co/product/multi-country-payroll](https://omnihr.co/product/multi-country-payroll) — `en`, 293 tokens, 0 env hits
5. [https://omnihr.co/product/performance](https://omnihr.co/product/performance) — `en`, 1,620 tokens, 0 env hits
6. [https://omnihr.co/product/employee-database](https://omnihr.co/product/employee-database) — `en`, 1,130 tokens, 0 env hits
7. [https://omnihr.co/product/expense](https://omnihr.co/product/expense) — `en`, 1,454 tokens, 0 env hits
8. [https://omnihr.co/industry/professional-services](https://omnihr.co/industry/professional-services) — `en`, 874 tokens, 0 env hits
9. [https://omnihr.co/product/document-management](https://omnihr.co/product/document-management) — `en`, 1,157 tokens, 0 env hits
10. [https://omnihr.co/product/attendance](https://omnihr.co/product/attendance) — `en`, 1,465 tokens, 0 env hits
11. [https://omnihr.co/product/time-off](https://omnihr.co/product/time-off) — `en`, 1,482 tokens, 0 env hits
12. [https://omnihr.co/product/workflow-automation](https://omnihr.co/product/workflow-automation) — `en`, 1,825 tokens, 0 env hits
13. [https://omnihr.co/product/reports-analytics](https://omnihr.co/product/reports-analytics) — `en`, 1,310 tokens, 0 env hits
14. [https://omnihr.co/product/surveys](https://omnihr.co/product/surveys) — `en`, 1,617 tokens, 1 env hits — keywords: `natural`×1
15. [https://omnihr.co/product/payroll](https://omnihr.co/product/payroll) — `en`, 446 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 16
- `climate` × 2
- `emissions` × 1
- `natural` × 1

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
