# Word Count Report: https://www.anakin.company

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,444
- **env_word_count:** 10
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://anakin.company/](https://anakin.company/)

## Sources cited (pages crawled)

1. [https://anakin.company/](https://anakin.company/) — `en`, 1,111 tokens, 0 env hits
2. [https://anakin.company/about-us](https://anakin.company/about-us) — `en`, 422 tokens, 0 env hits
3. [https://anakin.company/blogs/building-a-high-impact-web-data-strategy-for-the-food-delivery-industry-a-2025-guide](https://anakin.company/blogs/building-a-high-impact-web-data-strategy-for-the-food-delivery-industry-a-2025-guide) — `en`, 1,351 tokens, 2 env hits — keywords: `environment`×2
4. [https://anakin.company/glossary/stockout-impact-analysis](https://anakin.company/glossary/stockout-impact-analysis) — `en`, 709 tokens, 2 env hits — keywords: `erode`×1, `sustainable`×1
5. [https://anakin.company/food-delivery](https://anakin.company/food-delivery) — `en`, 359 tokens, 1 env hits — keywords: `environments`×1
6. [https://anakin.company/blogs/invisible-war-real-time-intelligence-market-advantage](https://anakin.company/blogs/invisible-war-real-time-intelligence-market-advantage) — `en`, 1,614 tokens, 2 env hits — keywords: `erosion`×1, `environment`×1
7. [https://anakin.company/insurance](https://anakin.company/insurance) — `en`, 348 tokens, 0 env hits
8. [https://anakin.company/blogs/a-complete-guide-to-dynamic-pricing-in-ecommerce](https://anakin.company/blogs/a-complete-guide-to-dynamic-pricing-in-ecommerce) — `en`, 1,563 tokens, 2 env hits — keywords: `preserve`×1, `erosion`×1
9. [https://anakin.company/assortment-data](https://anakin.company/assortment-data) — `en`, 320 tokens, 0 env hits
10. [https://anakin.company/ecommerce-intelligence](https://anakin.company/ecommerce-intelligence) — `en`, 350 tokens, 0 env hits
11. [https://anakin.company/retail](https://anakin.company/retail) — `en`, 324 tokens, 0 env hits
12. [https://anakin.company/availability-tracking](https://anakin.company/availability-tracking) — `en`, 256 tokens, 0 env hits
13. [https://anakin.company/demand-planning](https://anakin.company/demand-planning) — `en`, 276 tokens, 0 env hits
14. [https://anakin.company/blogs/why-growth-teams-are-rethinking-competitive-intelligence](https://anakin.company/blogs/why-growth-teams-are-rethinking-competitive-intelligence) — `en`, 1,101 tokens, 1 env hits — keywords: `natural`×1
15. [https://anakin.company/ride-hailing](https://anakin.company/ride-hailing) — `en`, 340 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `erosion` × 2
- `erode` × 1
- `sustainable` × 1
- `environments` × 1
- `preserve` × 1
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
