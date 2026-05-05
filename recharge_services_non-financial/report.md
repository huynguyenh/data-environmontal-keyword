# Word Count Report: https://www.recharge.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 5,980
- **env_word_count:** 254
- **env_orientation_raw:** 4.25%

## Multi-language alternates declared by site

- `id` → [https://recharge.id/](https://recharge.id/)

## Sources cited (pages crawled)

1. [https://recharge.id/](https://recharge.id/) — `id`, 636 tokens, 32 env hits — keywords: `recharge`×31, `recharge-mu`×1
2. [https://recharge.id/about](https://recharge.id/about) — `id`, 299 tokens, 10 env hits — keywords: `recharge`×10
3. [https://recharge.id/en/about](https://recharge.id/en/about) — `en`, 339 tokens, 13 env hits — keywords: `recharge`×10, `energy`×3
4. [https://recharge.id/product](https://recharge.id/product) — `id`, 163 tokens, 9 env hits — keywords: `recharge`×9
5. [https://recharge.id/new-user](https://recharge.id/new-user) — `id`, 509 tokens, 22 env hits — keywords: `recharge`×22
6. [https://recharge.id/en](https://recharge.id/en) — `en`, 684 tokens, 30 env hits — keywords: `recharge`×30
7. [https://recharge.id/vending-machine](https://recharge.id/vending-machine) — `id`, 399 tokens, 17 env hits — keywords: `recharge`×17
8. [https://recharge.id/location](https://recharge.id/location) — `id`, 62 tokens, 3 env hits — keywords: `recharge`×3
9. [https://recharge.id/advertising](https://recharge.id/advertising) — `id`, 266 tokens, 9 env hits — keywords: `recharge`×9
10. [https://recharge.id/en/product](https://recharge.id/en/product) — `en`, 183 tokens, 8 env hits — keywords: `recharge`×8
11. [https://recharge.id/en/location](https://recharge.id/en/location) — `en`, 64 tokens, 3 env hits — keywords: `recharge`×3
12. [https://recharge.id/en/new-user](https://recharge.id/en/new-user) — `en`, 565 tokens, 22 env hits — keywords: `recharge`×22
13. [https://recharge.id/en/vending-machine](https://recharge.id/en/vending-machine) — `en`, 398 tokens, 14 env hits — keywords: `recharge`×14
14. [https://recharge.id/en/advertising](https://recharge.id/en/advertising) — `mixed`, 219 tokens, 9 env hits — keywords: `recharge`×9
15. [https://recharge.id/faq](https://recharge.id/faq) — `id`, 1,194 tokens, 53 env hits — keywords: `recharge`×52, `recharger`×1

## Env-word breakdown (matched, in original language)

- `recharge` × 249
- `energy` × 3
- `recharge-mu` × 1
- `recharger` × 1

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
