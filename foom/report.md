# Word Count Report: https://www.foom.id

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 11,460
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `id` → [https://foom.id/id-my](https://foom.id/id-my)
- `en` → [https://foom.id/en-my](https://foom.id/en-my)

## Sources cited (pages crawled)

1. [https://foom.id/](https://foom.id/) — `id`, 980 tokens, 0 env hits
2. [https://foom.id/a/product-package/bb/wr1yxpgnhw](https://foom.id/a/product-package/bb/wr1yxpgnhw) — `en`, 424 tokens, 0 env hits
3. [https://foom.id/products/foom-x-switch-green-bundling-icy-honeydew-15-ml](https://foom.id/products/foom-x-switch-green-bundling-icy-honeydew-15-ml) — `id`, 843 tokens, 0 env hits
4. [https://foom.id/blogs/product](https://foom.id/blogs/product) — `en`, 554 tokens, 0 env hits
5. [https://foom.id/products/veni-peach-wg-inhale-exhale-series](https://foom.id/products/veni-peach-wg-inhale-exhale-series) — `en`, 676 tokens, 0 env hits
6. [https://foom.id/products/foom-x-refillable-cartridge-ultra](https://foom.id/products/foom-x-refillable-cartridge-ultra) — `id`, 790 tokens, 0 env hits
7. [https://foom.id/products/pod-x-switch-pink-icy-mango-15-ml](https://foom.id/products/pod-x-switch-pink-icy-mango-15-ml) — `mixed`, 599 tokens, 0 env hits
8. [https://foom.id/products/prefilled-cartridge-foom-x](https://foom.id/products/prefilled-cartridge-foom-x) — `id`, 1,156 tokens, 3 env hits — keywords: `watermelon`×3
9. [https://foom.id/apps/product-registration](https://foom.id/apps/product-registration) — `en`, 424 tokens, 0 env hits
10. [https://foom.id/products/foom-x-switch-black-bundling-red-apple-15-ml](https://foom.id/products/foom-x-switch-black-bundling-red-apple-15-ml) — `id`, 843 tokens, 0 env hits
11. [https://foom.id/products/pod-x-weird-genius-bundling-liquid-15ml](https://foom.id/products/pod-x-weird-genius-bundling-liquid-15ml) — `id`, 1,097 tokens, 2 env hits — keywords: `water`×2
12. [https://foom.id/products/vici-guava-wg-inhale-exhale-series](https://foom.id/products/vici-guava-wg-inhale-exhale-series) — `mixed`, 682 tokens, 0 env hits
13. [https://foom.id/products/foom-tangy-milk-series-tangy-milk-lychee-30-ml](https://foom.id/products/foom-tangy-milk-series-tangy-milk-lychee-30-ml) — `en`, 843 tokens, 0 env hits
14. [https://foom.id/products/foom-tangy-milk-series-tangy-milk-30-ml](https://foom.id/products/foom-tangy-milk-series-tangy-milk-30-ml) — `mixed`, 706 tokens, 0 env hits
15. [https://foom.id/products/foom-tangy-milk-series-tangy-milk-peach-30-ml](https://foom.id/products/foom-tangy-milk-series-tangy-milk-peach-30-ml) — `id`, 843 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `watermelon` × 3
- `water` × 2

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
