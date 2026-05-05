# Word Count Report: https://www.metalearner.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,154
- **env_word_count:** 15
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://metalearner.ai/](https://metalearner.ai/)

## Sources cited (pages crawled)

1. [https://metalearner.ai/](https://metalearner.ai/) — `en`, 494 tokens, 0 env hits
2. [https://metalearner.ai/company](https://metalearner.ai/company) — `en`, 843 tokens, 0 env hits
3. [https://metalearner.ai/demo-roi](https://metalearner.ai/demo-roi) — `en`, 304 tokens, 0 env hits
4. [https://metalearner.ai/blog](https://metalearner.ai/blog) — `en`, 442 tokens, 0 env hits
5. [https://metalearner.ai/blog/experiential-ontology](https://metalearner.ai/blog/experiential-ontology) — `en`, 871 tokens, 0 env hits
6. [https://metalearner.ai/blog/the-true-problem](https://metalearner.ai/blog/the-true-problem) — `en`, 721 tokens, 1 env hits — keywords: `environment`×1
7. [https://metalearner.ai/blog/sap-world](https://metalearner.ai/blog/sap-world) — `en`, 963 tokens, 0 env hits
8. [https://metalearner.ai/blog/data-readiness](https://metalearner.ai/blog/data-readiness) — `en`, 599 tokens, 1 env hits — keywords: `environments`×1
9. [https://metalearner.ai/blog/dynamic-pricing](https://metalearner.ai/blog/dynamic-pricing) — `en`, 1,344 tokens, 2 env hits — keywords: `natural`×2
10. [https://metalearner.ai/blog/report-agent](https://metalearner.ai/blog/report-agent) — `en`, 773 tokens, 0 env hits
11. [https://metalearner.ai/blog/data-asset](https://metalearner.ai/blog/data-asset) — `en`, 708 tokens, 1 env hits — keywords: `waste`×1
12. [https://metalearner.ai/blog/ai-agents](https://metalearner.ai/blog/ai-agents) — `en`, 839 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://metalearner.ai/blog/ai-data-queries](https://metalearner.ai/blog/ai-data-queries) — `en`, 2,317 tokens, 7 env hits — keywords: `natural`×4, `environments`×2, `erode`×1
14. [https://metalearner.ai/blog/next-gen-forecast-pipeline](https://metalearner.ai/blog/next-gen-forecast-pipeline) — `en`, 1,357 tokens, 1 env hits — keywords: `environments`×1
15. [https://metalearner.ai/blog/metalearner-ontology](https://metalearner.ai/blog/metalearner-ontology) — `en`, 579 tokens, 1 env hits — keywords: `erosion`×1

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `environments` × 4
- `environment` × 1
- `waste` × 1
- `sustainable` × 1
- `erode` × 1
- `erosion` × 1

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
