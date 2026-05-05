# Word Count Report: https://www.useamp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 20,356
- **env_word_count:** 12
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://useamp.com/](https://useamp.com/)

## Sources cited (pages crawled)

1. [https://useamp.com/](https://useamp.com/) — `en`, 1,830 tokens, 1 env hits — keywords: `erosion`×1
2. [https://useamp.com/about-us](https://useamp.com/about-us) — `en`, 557 tokens, 0 env hits
3. [https://useamp.com/products/analytics/customer-journey](https://useamp.com/products/analytics/customer-journey) — `en`, 1,764 tokens, 2 env hits — keywords: `recharge`×2
4. [https://useamp.com/products/analytics/lifetime-value](https://useamp.com/products/analytics/lifetime-value) — `en`, 1,628 tokens, 1 env hits — keywords: `recharge`×1
5. [https://useamp.com/products/bundles](https://useamp.com/products/bundles) — `en`, 1,244 tokens, 0 env hits
6. [https://useamp.com/products/analytics/lifetimely-vs-triple-whale](https://useamp.com/products/analytics/lifetimely-vs-triple-whale) — `en`, 1,305 tokens, 1 env hits — keywords: `recharge`×1
7. [https://useamp.com/products/analytics/profit-loss](https://useamp.com/products/analytics/profit-loss) — `en`, 1,770 tokens, 1 env hits — keywords: `recharge`×1
8. [https://useamp.com/products/analytics](https://useamp.com/products/analytics) — `en`, 2,520 tokens, 1 env hits — keywords: `recharge`×1
9. [https://useamp.com/products/amp-ai](https://useamp.com/products/amp-ai) — `en`, 316 tokens, 1 env hits — keywords: `wasting`×1
10. [https://useamp.com/products/analytics/attribution](https://useamp.com/products/analytics/attribution) — `en`, 1,630 tokens, 1 env hits — keywords: `recharge`×1
11. [https://useamp.com/products/slide-cart](https://useamp.com/products/slide-cart) — `en`, 1,476 tokens, 0 env hits
12. [https://useamp.com/products/back-in-stock](https://useamp.com/products/back-in-stock) — `en`, 1,562 tokens, 0 env hits
13. [https://useamp.com/products](https://useamp.com/products) — `en`, 119 tokens, 0 env hits
14. [https://useamp.com/products/analytics/lifetimely-vs-beprofit](https://useamp.com/products/analytics/lifetimely-vs-beprofit) — `en`, 1,334 tokens, 1 env hits — keywords: `recharge`×1
15. [https://useamp.com/products/analytics/lifetimely-vs-polar-analytics](https://useamp.com/products/analytics/lifetimely-vs-polar-analytics) — `en`, 1,301 tokens, 2 env hits — keywords: `recharge`×2

## Env-word breakdown (matched, in original language)

- `recharge` × 10
- `erosion` × 1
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
