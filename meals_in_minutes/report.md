# Word Count Report: https://www.mealsinminutes.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 15,667
- **env_word_count:** 72
- **env_orientation_raw:** 0.46%

## Sources cited (pages crawled)

1. [https://mealsinminutes.sg/](https://mealsinminutes.sg/) — `en`, 384 tokens, 1 env hits — keywords: `natural`×1
2. [https://mealsinminutes.sg/products/our-favorite-bundle](https://mealsinminutes.sg/products/our-favorite-bundle) — `en`, 282 tokens, 0 env hits
3. [https://mealsinminutes.sg/products/thai-lime-fish](https://mealsinminutes.sg/products/thai-lime-fish) — `en`, 241 tokens, 3 env hits — keywords: `water`×1, `preserves`×1, `energy`×1
4. [https://mealsinminutes.sg/products/butter-parsley-fish](https://mealsinminutes.sg/products/butter-parsley-fish) — `en`, 249 tokens, 2 env hits — keywords: `preserves`×1, `energy`×1
5. [https://mealsinminutes.sg/products/joes-burger](https://mealsinminutes.sg/products/joes-burger) — `en`, 226 tokens, 1 env hits — keywords: `energy`×1
6. [https://mealsinminutes.sg/pages/time-slots](https://mealsinminutes.sg/pages/time-slots) — `en`, 203 tokens, 0 env hits
7. [https://mealsinminutes.sg/collections/base](https://mealsinminutes.sg/collections/base) — `en`, 587 tokens, 3 env hits — keywords: `energy`×2, `wastage`×1
8. [https://mealsinminutes.sg/pages/for-businesses](https://mealsinminutes.sg/pages/for-businesses) — `en`, 228 tokens, 1 env hits — keywords: `waste`×1
9. [https://mealsinminutes.sg/pages/longevity-kitchen](https://mealsinminutes.sg/pages/longevity-kitchen) — `en`, 1,385 tokens, 14 env hits — keywords: `water`×6, `energy`×5, `natural`×2, `preservatives`×1
10. [https://mealsinminutes.sg/collections/proteins](https://mealsinminutes.sg/collections/proteins) — `en`, 2,889 tokens, 8 env hits — keywords: `energy`×4, `preserves`×3, `water`×1
11. [https://mealsinminutes.sg/collections/all](https://mealsinminutes.sg/collections/all) — `en`, 6,064 tokens, 23 env hits — keywords: `energy`×16, `preserves`×3, `water`×3, `wastage`×1
12. [https://mealsinminutes.sg/apps/subscriptions/bb/msniGgVh](https://mealsinminutes.sg/apps/subscriptions/bb/msniGgVh) — `en`, 39 tokens, 0 env hits
13. [https://mealsinminutes.sg/collections/sides](https://mealsinminutes.sg/collections/sides) — `en`, 1,644 tokens, 9 env hits — keywords: `energy`×9
14. [https://mealsinminutes.sg/collections/pasta](https://mealsinminutes.sg/collections/pasta) — `en`, 1,070 tokens, 5 env hits — keywords: `energy`×3, `water`×2
15. [https://mealsinminutes.sg/pages/how-to](https://mealsinminutes.sg/pages/how-to) — `en`, 176 tokens, 2 env hits — keywords: `water`×2

## Env-word breakdown (matched, in original language)

- `energy` × 42
- `water` × 15
- `preserves` × 8
- `natural` × 3
- `wastage` × 2
- `waste` × 1
- `preservatives` × 1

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
