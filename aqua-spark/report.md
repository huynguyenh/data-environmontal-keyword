# Word Count Report: https://www.aqua-spark.nl

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,881
- **env_word_count:** 67
- **env_orientation_raw:** 1.73%

## Multi-language alternates declared by site

- `en` → [https://aqua-spark.nl/](https://aqua-spark.nl/)

## Sources cited (pages crawled)

1. [https://aqua-spark.nl/](https://aqua-spark.nl/) — `en`, 333 tokens, 8 env hits — keywords: `sustainable`×4, `waste`×2, `natural`×1, `environmental`×1
2. [https://aqua-spark.nl/about-us](https://aqua-spark.nl/about-us) — `en`, 565 tokens, 11 env hits — keywords: `sustainable`×5, `environmental`×2, `waste`×2, `sustainability`×1, `natural`×1
3. [https://aqua-spark.nl/impact-report-2021-online-reader](https://aqua-spark.nl/impact-report-2021-online-reader) — `en`, 303 tokens, 0 env hits
4. [https://aqua-spark.nl/impact-report-2022-online-reader](https://aqua-spark.nl/impact-report-2022-online-reader) — `en`, 12 tokens, 0 env hits
5. [https://aqua-spark.nl/grievances-submission](https://aqua-spark.nl/grievances-submission) — `en`, 59 tokens, 0 env hits
6. [https://aqua-spark.nl/kid](https://aqua-spark.nl/kid) — `en`, 167 tokens, 0 env hits
7. [https://aqua-spark.nl/portfolio](https://aqua-spark.nl/portfolio) — `en`, 1,037 tokens, 24 env hits — keywords: `sustainable`×9, `waste`×4, `water`×3, `natural`×2, `energy`×2, `environmental`×1, `conservation`×1, `environmentally`×1, `carbon`×1
8. [https://aqua-spark.nl/aqua-insights](https://aqua-spark.nl/aqua-insights) — `en`, 155 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://aqua-spark.nl/reports/sustainable-blue-economy-finance-initiative-annual-report-2024](https://aqua-spark.nl/reports/sustainable-blue-economy-finance-initiative-annual-report-2024) — `en`, 153 tokens, 5 env hits — keywords: `sustainable`×5
10. [https://aqua-spark.nl/reports/aqua-spark-2024-impact-report](https://aqua-spark.nl/reports/aqua-spark-2024-impact-report) — `en`, 153 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://aqua-spark.nl/reports/sustainable-blue-economy-finance-initiative-annual-report-2023](https://aqua-spark.nl/reports/sustainable-blue-economy-finance-initiative-annual-report-2023) — `en`, 150 tokens, 5 env hits — keywords: `sustainable`×5
12. [https://aqua-spark.nl/foundation](https://aqua-spark.nl/foundation) — `en`, 649 tokens, 11 env hits — keywords: `sustainable`×11
13. [https://aqua-spark.nl/subscribe-to-the-newsletter](https://aqua-spark.nl/subscribe-to-the-newsletter) — `en`, 58 tokens, 0 env hits
14. [https://aqua-spark.nl/team](https://aqua-spark.nl/team) — `?`, 0 tokens, 0 env hits
15. [https://aqua-spark.nl/submit-your-business-plan](https://aqua-spark.nl/submit-your-business-plan) — `en`, 87 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 42
- `waste` × 8
- `natural` × 4
- `environmental` × 4
- `water` × 3
- `energy` × 2
- `sustainability` × 1
- `conservation` × 1
- `environmentally` × 1
- `carbon` × 1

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
