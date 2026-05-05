# Word Count Report: https://www.mitohealth.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,728
- **env_word_count:** 28
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://mitohealth.com/](https://mitohealth.com/)

## Sources cited (pages crawled)

1. [https://mitohealth.com/](https://mitohealth.com/) — `en`, 3,815 tokens, 8 env hits — keywords: `energy`×6, `sustainable`×1, `environmental`×1
2. [https://mitohealth.com/about](https://mitohealth.com/about) — `en`, 276 tokens, 0 env hits
3. [https://mitohealth.com/products/environmental-allergy-profile](https://mitohealth.com/products/environmental-allergy-profile) — `en`, 1,974 tokens, 5 env hits — keywords: `environmental`×4, `watery`×1
4. [https://mitohealth.com/products/igf-1](https://mitohealth.com/products/igf-1) — `en`, 2,068 tokens, 2 env hits — keywords: `energy`×2
5. [https://mitohealth.com/products/cholesterol-particle-test](https://mitohealth.com/products/cholesterol-particle-test) — `en`, 2,080 tokens, 0 env hits
6. [https://mitohealth.com/products/autoimmune-disease-test](https://mitohealth.com/products/autoimmune-disease-test) — `en`, 2,026 tokens, 2 env hits — keywords: `preserve`×1, `environmental`×1
7. [https://mitohealth.com/products/gut-microbiome-test](https://mitohealth.com/products/gut-microbiome-test) — `en`, 2,061 tokens, 1 env hits — keywords: `environmental`×1
8. [https://mitohealth.com/products/galleri-cancer-screening-test](https://mitohealth.com/products/galleri-cancer-screening-test) — `en`, 2,156 tokens, 0 env hits
9. [https://mitohealth.com/products/mthfr-genetic-test](https://mitohealth.com/products/mthfr-genetic-test) — `en`, 1,977 tokens, 0 env hits
10. [https://mitohealth.com/products/food-allergy-profile](https://mitohealth.com/products/food-allergy-profile) — `?`, 0 tokens, 0 env hits
11. [https://mitohealth.com/products/mito-core-panel](https://mitohealth.com/products/mito-core-panel) — `en`, 2,682 tokens, 3 env hits — keywords: `energy`×2, `carbon`×1
12. [https://mitohealth.com/products](https://mitohealth.com/products) — `en`, 1,617 tokens, 4 env hits — keywords: `energy`×2, `environmental`×1, `sustainable`×1
13. [https://mitohealth.com/products/heavy-metals-test](https://mitohealth.com/products/heavy-metals-test) — `en`, 1,968 tokens, 3 env hits — keywords: `toxicity`×1, `energy`×1, `environmental`×1
14. [https://mitohealth.com/build-your-own](https://mitohealth.com/build-your-own) — `en`, 14 tokens, 0 env hits
15. [https://mitohealth.com/gift](https://mitohealth.com/gift) — `en`, 14 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `environmental` × 9
- `sustainable` × 2
- `watery` × 1
- `preserve` × 1
- `carbon` × 1
- `toxicity` × 1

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
