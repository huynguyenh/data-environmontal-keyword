# Word Count Report: https://www.shakesalad.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,387
- **env_word_count:** 14
- **env_orientation_raw:** 0.59%

## Multi-language alternates declared by site

- `en` → [https://shakesalad.com/](https://shakesalad.com/)

## Sources cited (pages crawled)

1. [https://shakesalad.com/](https://shakesalad.com/) — `en`, 50 tokens, 0 env hits
2. [https://shakesalad.com/products/nommi-si-ji-chun-oolong-tea](https://shakesalad.com/products/nommi-si-ji-chun-oolong-tea) — `en`, 113 tokens, 1 env hits — keywords: `water`×1
3. [https://shakesalad.com/search](https://shakesalad.com/search) — `en`, 54 tokens, 0 env hits
4. [https://shakesalad.com/collections/chia-pudding](https://shakesalad.com/collections/chia-pudding) — `en`, 173 tokens, 2 env hits — keywords: `water`×2
5. [https://shakesalad.com/collections/wraps](https://shakesalad.com/collections/wraps) — `en`, 232 tokens, 0 env hits
6. [https://shakesalad.com/collections/mini-salads](https://shakesalad.com/collections/mini-salads) — `en`, 288 tokens, 0 env hits
7. [https://shakesalad.com/customer_authentication/redirect?locale=en&region_country=SG](https://shakesalad.com/customer_authentication/redirect?locale=en&region_country=SG) — `?`, 0 tokens, 0 env hits
8. [https://shakesalad.com/collections/salads](https://shakesalad.com/collections/salads) — `en`, 573 tokens, 0 env hits
9. [https://shakesalad.com/collections/soy](https://shakesalad.com/collections/soy) — `en`, 165 tokens, 2 env hits — keywords: `water`×2
10. [https://shakesalad.com/sitemap_products_1.xml?from=5981352460467&amp;to=9477712347357](https://shakesalad.com/sitemap_products_1.xml?from=5981352460467&amp;to=9477712347357) — `?`, 0 tokens, 0 env hits
11. [https://shakesalad.com/products/strawberry-matcha-chia-pudding](https://shakesalad.com/products/strawberry-matcha-chia-pudding) — `en`, 191 tokens, 5 env hits — keywords: `water`×3, `preservative`×1, `natural`×1
12. [https://shakesalad.com/products/mango-chia-pudding](https://shakesalad.com/products/mango-chia-pudding) — `en`, 169 tokens, 4 env hits — keywords: `water`×2, `natural`×2
13. [https://shakesalad.com/products/caesar-chicken-wrap](https://shakesalad.com/products/caesar-chicken-wrap) — `en`, 119 tokens, 0 env hits
14. [https://shakesalad.com/products/maple-herb-baked-chicken-wrap](https://shakesalad.com/products/maple-herb-baked-chicken-wrap) — `en`, 134 tokens, 0 env hits
15. [https://shakesalad.com/products/roast-beef-potato-wrap](https://shakesalad.com/products/roast-beef-potato-wrap) — `en`, 126 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 10
- `natural` × 3
- `preservative` × 1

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
