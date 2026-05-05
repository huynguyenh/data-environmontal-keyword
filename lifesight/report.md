# Word Count Report: https://www.lifesight.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,498
- **env_word_count:** 11
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://lifesight.io/](https://lifesight.io/)

## Sources cited (pages crawled)

1. [https://lifesight.io/](https://lifesight.io/) — `en`, 1,282 tokens, 0 env hits
2. [https://lifesight.io/about-us](https://lifesight.io/about-us) — `en`, 570 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://lifesight.io/solutions/quantify-omnichannel-impact](https://lifesight.io/solutions/quantify-omnichannel-impact) — `en`, 769 tokens, 0 env hits
4. [https://lifesight.io/events/forecasting-incremental-revenue-growth-a-marketing-or-finance-responsibility](https://lifesight.io/events/forecasting-incremental-revenue-growth-a-marketing-or-finance-responsibility) — `en`, 512 tokens, 0 env hits
5. [https://lifesight.io/glossary/incremental-impact](https://lifesight.io/glossary/incremental-impact) — `en`, 686 tokens, 0 env hits
6. [https://lifesight.io/glossary/causal-impact-analysis](https://lifesight.io/glossary/causal-impact-analysis) — `en`, 686 tokens, 0 env hits
7. [https://lifesight.io/solutions/cfo-finance](https://lifesight.io/solutions/cfo-finance) — `en`, 850 tokens, 0 env hits
8. [https://lifesight.io/product/incrementality-adjusted-attribution](https://lifesight.io/product/incrementality-adjusted-attribution) — `en`, 826 tokens, 1 env hits — keywords: `wasted`×1
9. [https://lifesight.io/solutions/data-analytics](https://lifesight.io/solutions/data-analytics) — `en`, 705 tokens, 1 env hits — keywords: `environment`×1
10. [https://lifesight.io/solutions/forecast-profitable-growth](https://lifesight.io/solutions/forecast-profitable-growth) — `en`, 767 tokens, 1 env hits — keywords: `wasted`×1
11. [https://lifesight.io/solutions/retail-cpg](https://lifesight.io/solutions/retail-cpg) — `en`, 904 tokens, 1 env hits — keywords: `environments`×1
12. [https://lifesight.io/platform](https://lifesight.io/platform) — `en`, 1,210 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
13. [https://lifesight.io/product/mia?ref=spotlight](https://lifesight.io/product/mia?ref=spotlight) — `en`, 661 tokens, 1 env hits — keywords: `erodes`×1
14. [https://lifesight.io/product](https://lifesight.io/product) — `en`, 315 tokens, 0 env hits
15. [https://lifesight.io/solutions/maximize-media-efficiency](https://lifesight.io/solutions/maximize-media-efficiency) — `en`, 755 tokens, 3 env hits — keywords: `wasted`×1, `waste`×1, `wasting`×1

## Env-word breakdown (matched, in original language)

- `wasted` × 3
- `sustainable` × 2
- `environment` × 2
- `environments` × 1
- `erodes` × 1
- `waste` × 1
- `wasting` × 1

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
