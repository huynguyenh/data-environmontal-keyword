# Word Count Report: https://www.augmentus.tech

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,345
- **env_word_count:** 16
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://augmentus.tech/](https://augmentus.tech/)

## Sources cited (pages crawled)

1. [https://augmentus.tech/](https://augmentus.tech/) — `en`, 633 tokens, 0 env hits
2. [https://augmentus.tech/about-us](https://augmentus.tech/about-us) — `en`, 477 tokens, 1 env hits — keywords: `energy`×1
3. [https://augmentus.tech/solutions-finishing](https://augmentus.tech/solutions-finishing) — `en`, 1,261 tokens, 0 env hits
4. [https://augmentus.tech/product/product-pro](https://augmentus.tech/product/product-pro) — `en`, 1,137 tokens, 1 env hits — keywords: `energy`×1
5. [https://augmentus.tech/solutions-welding](https://augmentus.tech/solutions-welding) — `en`, 1,224 tokens, 0 env hits
6. [https://augmentus.tech/solutions-spraying](https://augmentus.tech/solutions-spraying) — `en`, 1,279 tokens, 0 env hits
7. [https://augmentus.tech/product](https://augmentus.tech/product) — `en`, 1,244 tokens, 2 env hits — keywords: `environment`×2
8. [https://augmentus.tech/product/product-auto](https://augmentus.tech/product/product-auto) — `en`, 891 tokens, 1 env hits — keywords: `energy`×1
9. [https://augmentus.tech/product/product-core](https://augmentus.tech/product/product-core) — `en`, 1,276 tokens, 3 env hits — keywords: `environment`×2, `energy`×1
10. [https://augmentus.tech/blog](https://augmentus.tech/blog) — `?`, 0 tokens, 0 env hits
11. [https://augmentus.tech/blogs/recap-augmentus-hannover-messe-2026](https://augmentus.tech/blogs/recap-augmentus-hannover-messe-2026) — `en`, 685 tokens, 1 env hits — keywords: `environment`×1
12. [https://augmentus.tech/augmentus-system-integrator-program](https://augmentus.tech/augmentus-system-integrator-program) — `en`, 705 tokens, 0 env hits
13. [https://augmentus.tech/release-notes](https://augmentus.tech/release-notes) — `en`, 1,149 tokens, 2 env hits — keywords: `preserve`×1, `environments`×1
14. [https://augmentus.tech/blogs/kuka-robot-programming](https://augmentus.tech/blogs/kuka-robot-programming) — `en`, 1,623 tokens, 4 env hits — keywords: `environment`×4
15. [https://augmentus.tech/our-careers](https://augmentus.tech/our-careers) — `en`, 761 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `energy` × 4
- `preserve` × 1
- `environments` × 1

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
