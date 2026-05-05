# Word Count Report: https://www.biomarking.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,958
- **env_word_count:** 1
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://biomarking.com/](https://biomarking.com/)

## Sources cited (pages crawled)

1. [https://biomarking.com/](https://biomarking.com/) — `en`, 410 tokens, 0 env hits
2. [https://biomarking.com/about-us](https://biomarking.com/about-us) — `en`, 372 tokens, 0 env hits
3. [https://biomarking.com/products/patient-app](https://biomarking.com/products/patient-app) — `en`, 484 tokens, 0 env hits
4. [https://biomarking.com/products/doctor-platform](https://biomarking.com/products/doctor-platform) — `en`, 798 tokens, 0 env hits
5. [https://biomarking.com/products/corporate-product](https://biomarking.com/products/corporate-product) — `en`, 211 tokens, 0 env hits
6. [https://biomarking.com/products](https://biomarking.com/products) — `en`, 82 tokens, 0 env hits
7. [https://biomarking.com/2024/11/25/hello-world](https://biomarking.com/2024/11/25/hello-world) — `en`, 136 tokens, 0 env hits
8. [https://biomarking.com/sample-page](https://biomarking.com/sample-page) — `en`, 242 tokens, 0 env hits
9. [https://biomarking.com/style-guide](https://biomarking.com/style-guide) — `en`, 107 tokens, 0 env hits
10. [https://biomarking.com/digitalreport](https://biomarking.com/digitalreport) — `en`, 245 tokens, 0 env hits
11. [https://biomarking.com/faq](https://biomarking.com/faq) — `en`, 664 tokens, 1 env hits — keywords: `energy`×1
12. [https://biomarking.com/category/uncategorized](https://biomarking.com/category/uncategorized) — `en`, 102 tokens, 0 env hits
13. [https://biomarking.com/author/user](https://biomarking.com/author/user) — `en`, 105 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
