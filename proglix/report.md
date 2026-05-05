# Word Count Report: https://www.proglix.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,067
- **env_word_count:** 5
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://proglix.com/en](https://proglix.com/en)

## Sources cited (pages crawled)

1. [https://proglix.com/en](https://proglix.com/en) — `en`, 483 tokens, 0 env hits
2. [https://proglix.com/en/about-us/about](https://proglix.com/en/about-us/about) — `en`, 538 tokens, 0 env hits
3. [https://proglix.com/en/about-us/debt-partners](https://proglix.com/en/about-us/debt-partners) — `en`, 109 tokens, 0 env hits
4. [https://proglix.com/en/about-us?s=investors](https://proglix.com/en/about-us?s=investors) — `?`, 0 tokens, 0 env hits
5. [https://proglix.com/en/about-us/investors](https://proglix.com/en/about-us/investors) — `en`, 110 tokens, 0 env hits
6. [https://proglix.com/en/products](https://proglix.com/en/products) — `en`, 160 tokens, 0 env hits
7. [https://proglix.com/en/products?c=flat](https://proglix.com/en/products?c=flat) — `en`, 124 tokens, 0 env hits
8. [https://proglix.com/en/products?c=steel](https://proglix.com/en/products?c=steel) — `en`, 147 tokens, 0 env hits
9. [https://proglix.com/en/products/steel-plate](https://proglix.com/en/products/steel-plate) — `en`, 254 tokens, 1 env hits — keywords: `carbon`×1
10. [https://proglix.com/en/products?c=coil](https://proglix.com/en/products?c=coil) — `en`, 126 tokens, 0 env hits
11. [https://proglix.com/en/products?c=long](https://proglix.com/en/products?c=long) — `en`, 126 tokens, 0 env hits
12. [https://proglix.com/en/products?c=downstream](https://proglix.com/en/products?c=downstream) — `en`, 119 tokens, 0 env hits
13. [https://proglix.com/en/products/galvanized-coil](https://proglix.com/en/products/galvanized-coil) — `en`, 281 tokens, 1 env hits — keywords: `water`×1
14. [https://proglix.com/en/products/galvalume-coil](https://proglix.com/en/products/galvalume-coil) — `en`, 320 tokens, 1 env hits — keywords: `water`×1
15. [https://proglix.com/en/products/steel-pipes](https://proglix.com/en/products/steel-pipes) — `en`, 170 tokens, 2 env hits — keywords: `carbon`×1, `water`×1

## Env-word breakdown (matched, in original language)

- `water` × 3
- `carbon` × 2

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
