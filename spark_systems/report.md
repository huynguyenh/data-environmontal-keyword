# Word Count Report: https://www.sparksystems.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,717
- **env_word_count:** 26
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://sparksystems.sg/](https://sparksystems.sg/)

## Sources cited (pages crawled)

1. [https://sparksystems.sg/](https://sparksystems.sg/) — `en`, 7,107 tokens, 10 env hits — keywords: `environment`×5, `sustainability`×3, `environmental`×1, `environments`×1
2. [https://sparksystems.sg/spark-systems-fintech-appoints-chief-sustainability-officer-on-the-road-to-sustainability](https://sparksystems.sg/spark-systems-fintech-appoints-chief-sustainability-officer-on-the-road-to-sustainability) — `en`, 331 tokens, 14 env hits — keywords: `sustainability`×7, `environmental`×3, `carbon`×1, `sustainable`×1, `environment`×1, `pollution`×1
3. [https://sparksystems.sg/submission](https://sparksystems.sg/submission) — `en`, 57 tokens, 0 env hits
4. [https://sparksystems.sg/spark-systems-to-deliver-next-generation-fx-trading-platform-for-ocbc](https://sparksystems.sg/spark-systems-to-deliver-next-generation-fx-trading-platform-for-ocbc) — `en`, 545 tokens, 0 env hits
5. [https://sparksystems.sg/singapore-asias-rising-powerhouse-in-institutional-fx-spark-systems](https://sparksystems.sg/singapore-asias-rising-powerhouse-in-institutional-fx-spark-systems) — `en`, 800 tokens, 1 env hits — keywords: `natural`×1
6. [https://sparksystems.sg/data-protection-notice-job](https://sparksystems.sg/data-protection-notice-job) — `en`, 1,586 tokens, 0 env hits
7. [https://sparksystems.sg/spark-systems-fintica-ai-and-spark-systems-of-singapore-form-strategic-partnership](https://sparksystems.sg/spark-systems-fintica-ai-and-spark-systems-of-singapore-form-strategic-partnership) — `en`, 585 tokens, 0 env hits
8. [https://sparksystems.sg/data-protection-notice](https://sparksystems.sg/data-protection-notice) — `en`, 1,594 tokens, 0 env hits
9. [https://sparksystems.sg/spark-systems-listed-in-singapores-fastest-growing-companies-2023](https://sparksystems.sg/spark-systems-listed-in-singapores-fastest-growing-companies-2023) — `en`, 384 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://sparksystems.sg/atfx-announces-strategic-investment-in-spark-systems-to-enhance-institutional-offerings](https://sparksystems.sg/atfx-announces-strategic-investment-in-spark-systems-to-enhance-institutional-offerings) — `en`, 728 tokens, 0 env hits
11. [https://sparksystems.sg/intranet](https://sparksystems.sg/intranet) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 10
- `environment` × 6
- `environmental` × 4
- `sustainable` × 2
- `environments` × 1
- `carbon` × 1
- `pollution` × 1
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
