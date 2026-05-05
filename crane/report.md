# Word Count Report: https://www.wearecrane.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,298
- **env_word_count:** 11
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://wearecrane.com/](https://wearecrane.com/)

## Sources cited (pages crawled)

1. [https://wearecrane.com/](https://wearecrane.com/) — `en`, 273 tokens, 0 env hits
2. [https://wearecrane.com/pages/about](https://wearecrane.com/pages/about) — `en`, 518 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
3. [https://wearecrane.com/collections/activities/products/murder-at-the-gatsby-gala](https://wearecrane.com/collections/activities/products/murder-at-the-gatsby-gala) — `en`, 587 tokens, 1 env hits — keywords: `environment`×1
4. [https://wearecrane.com/collections/activities/products/the-banquet](https://wearecrane.com/collections/activities/products/the-banquet) — `en`, 297 tokens, 0 env hits
5. [https://wearecrane.com/collections/activities/products/art-bar](https://wearecrane.com/collections/activities/products/art-bar) — `en`, 560 tokens, 2 env hits — keywords: `environment`×1, `sustainability`×1
6. [https://wearecrane.com/collections/activities/products/nom-nom-cinema](https://wearecrane.com/collections/activities/products/nom-nom-cinema) — `en`, 417 tokens, 0 env hits
7. [https://wearecrane.com/collections/activities](https://wearecrane.com/collections/activities) — `en`, 430 tokens, 0 env hits
8. [https://wearecrane.com/collections/murder-mystery-dinner-series](https://wearecrane.com/collections/murder-mystery-dinner-series) — `en`, 325 tokens, 0 env hits
9. [https://wearecrane.com/pages/subscription](https://wearecrane.com/pages/subscription) — `en`, 192 tokens, 0 env hits
10. [https://wearecrane.com/pages/spaces](https://wearecrane.com/pages/spaces) — `en`, 425 tokens, 0 env hits
11. [https://wearecrane.com/pages/community](https://wearecrane.com/pages/community) — `en`, 361 tokens, 0 env hits
12. [https://wearecrane.com/sitemap_products_1.xml?from=7802670055563&amp;to=8150716711051](https://wearecrane.com/sitemap_products_1.xml?from=7802670055563&amp;to=8150716711051) — `?`, 0 tokens, 0 env hits
13. [https://wearecrane.com/collections/activities/products/the-dog-table](https://wearecrane.com/collections/activities/products/the-dog-table) — `en`, 638 tokens, 5 env hits — keywords: `water`×5
14. [https://wearecrane.com/collections/activities/products/the-hero-is-dead](https://wearecrane.com/collections/activities/products/the-hero-is-dead) — `en`, 650 tokens, 1 env hits — keywords: `energy`×1
15. [https://wearecrane.com/collections/activities/products/the-murder-at-cthulhu-manor](https://wearecrane.com/collections/activities/products/the-murder-at-cthulhu-manor) — `en`, 625 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 5
- `environment` × 3
- `natural` × 1
- `sustainability` × 1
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
