# Word Count Report: https://www.kairous.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,193
- **env_word_count:** 11
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://kairous.com/](https://kairous.com/)

## Sources cited (pages crawled)

1. [https://kairous.com/](https://kairous.com/) — `en`, 483 tokens, 0 env hits
2. [https://kairous.com/about-us](https://kairous.com/about-us) — `en`, 873 tokens, 3 env hits — keywords: `sustainability`×2, `energy`×1
3. [https://kairous.com/backing-bold-founders-transforming-industries](https://kairous.com/backing-bold-founders-transforming-industries) — `en`, 817 tokens, 2 env hits — keywords: `energy`×2
4. [https://kairous.com/our-team](https://kairous.com/our-team) — `en`, 3,402 tokens, 4 env hits — keywords: `waste`×1, `sustainable`×1, `environment`×1, `environments`×1
5. [https://kairous.com/media](https://kairous.com/media) — `en`, 251 tokens, 0 env hits
6. [https://kairous.com/private-equity](https://kairous.com/private-equity) — `en`, 306 tokens, 2 env hits — keywords: `sustainability`×2
7. [https://kairous.com/kairous-capital](https://kairous.com/kairous-capital) — `en`, 483 tokens, 0 env hits
8. [https://kairous.com/venture-capital](https://kairous.com/venture-capital) — `en`, 324 tokens, 0 env hits
9. [https://kairous.com/my-account](https://kairous.com/my-account) — `en`, 254 tokens, 0 env hits
10. [https://kairous.com/blog-standard](https://kairous.com/blog-standard) — `en`, 273 tokens, 0 env hits
11. [https://kairous.com/blog-grid-2-columns](https://kairous.com/blog-grid-2-columns) — `en`, 255 tokens, 0 env hits
12. [https://kairous.com/blog-grid-4-columns](https://kairous.com/blog-grid-4-columns) — `en`, 255 tokens, 0 env hits
13. [https://kairous.com/coming-soon](https://kairous.com/coming-soon) — `en`, 251 tokens, 0 env hits
14. [https://kairous.com/pxl-template/main-header-default](https://kairous.com/pxl-template/main-header-default) — `en`, 483 tokens, 0 env hits
15. [https://kairous.com/pxl-template/main-header-default-sticky](https://kairous.com/pxl-template/main-header-default-sticky) — `en`, 483 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 4
- `energy` × 3
- `waste` × 1
- `sustainable` × 1
- `environment` × 1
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
