# Word Count Report: https://www.polymerize.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,681
- **env_word_count:** 12
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://polymerize.io/](https://polymerize.io/)

## Sources cited (pages crawled)

1. [https://polymerize.io/](https://polymerize.io/) — `en`, 565 tokens, 2 env hits — keywords: `environments`×1, `sustainability`×1
2. [https://polymerize.io/company-pages/about](https://polymerize.io/company-pages/about) — `en`, 447 tokens, 3 env hits — keywords: `sustainability`×1, `energy`×1, `wasting`×1
3. [https://polymerize.io/products/connect](https://polymerize.io/products/connect) — `en`, 406 tokens, 0 env hits
4. [https://polymerize.io/products/labs](https://polymerize.io/products/labs) — `en`, 392 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://polymerize.io/products/polymerize-one](https://polymerize.io/products/polymerize-one) — `en`, 330 tokens, 0 env hits
6. [https://polymerize.io/resources/blogs](https://polymerize.io/resources/blogs) — `en`, 385 tokens, 0 env hits
7. [https://polymerize.io/knowledge-hub/blogs/from-data-chaos-to-real-impact-how-enterprises-can-unlock-material-informatics-without-waiting-for-perfect-data](https://polymerize.io/knowledge-hub/blogs/from-data-chaos-to-real-impact-how-enterprises-can-unlock-material-informatics-without-waiting-for-perfect-data) — `en`, 1,995 tokens, 5 env hits — keywords: `sustainable`×2, `environments`×1, `environmental`×1, `erosion`×1
8. [https://polymerize.io/knowledge-hub/interviews](https://polymerize.io/knowledge-hub/interviews) — `?`, 0 tokens, 0 env hits
9. [https://polymerize.io/events](https://polymerize.io/events) — `en`, 17 tokens, 0 env hits
10. [https://polymerize.io/knowledge-hub/webinar](https://polymerize.io/knowledge-hub/webinar) — `?`, 0 tokens, 0 env hits
11. [https://polymerize.io/resources/webinar](https://polymerize.io/resources/webinar) — `en`, 42 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://polymerize.io/resources/white-paper](https://polymerize.io/resources/white-paper) — `en`, 41 tokens, 0 env hits
13. [https://polymerize.io/knowledge-hub/blogs](https://polymerize.io/knowledge-hub/blogs) — `?`, 0 tokens, 0 env hits
14. [https://polymerize.io/resources/interviews](https://polymerize.io/resources/interviews) — `en`, 61 tokens, 0 env hits
15. [https://polymerize.io/knowledge-hub/white-paper](https://polymerize.io/knowledge-hub/white-paper) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `sustainable` × 3
- `environments` × 2
- `energy` × 1
- `wasting` × 1
- `environmental` × 1
- `erosion` × 1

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
