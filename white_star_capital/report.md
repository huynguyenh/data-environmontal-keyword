# Word Count Report: https://www.whitestarcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,070
- **env_word_count:** 14
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://whitestarcapital.com/](https://whitestarcapital.com/)

## Sources cited (pages crawled)

1. [https://whitestarcapital.com/](https://whitestarcapital.com/) — `en`, 542 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://whitestarcapital.com/esg](https://whitestarcapital.com/esg) — `en`, 273 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
3. [https://whitestarcapital.com/team](https://whitestarcapital.com/team) — `en`, 435 tokens, 0 env hits
4. [https://whitestarcapital.com/companies/freshly](https://whitestarcapital.com/companies/freshly) — `en`, 356 tokens, 0 env hits
5. [https://whitestarcapital.com/venture-fund](https://whitestarcapital.com/venture-fund) — `en`, 1,325 tokens, 0 env hits
6. [https://whitestarcapital.com/companies/seyna](https://whitestarcapital.com/companies/seyna) — `en`, 248 tokens, 0 env hits
7. [https://whitestarcapital.com/companies/finn-auto](https://whitestarcapital.com/companies/finn-auto) — `en`, 297 tokens, 3 env hits — keywords: `sustainable`×3
8. [https://whitestarcapital.com/philosophy](https://whitestarcapital.com/philosophy) — `en`, 507 tokens, 1 env hits — keywords: `environmental`×1
9. [https://whitestarcapital.com/companies/swing](https://whitestarcapital.com/companies/swing) — `en`, 336 tokens, 0 env hits
10. [https://whitestarcapital.com/companies](https://whitestarcapital.com/companies) — `en`, 701 tokens, 0 env hits
11. [https://whitestarcapital.com/news](https://whitestarcapital.com/news) — `en`, 460 tokens, 0 env hits
12. [https://whitestarcapital.com/companies/ledn](https://whitestarcapital.com/companies/ledn) — `en`, 338 tokens, 0 env hits
13. [https://whitestarcapital.com/companies/clark](https://whitestarcapital.com/companies/clark) — `en`, 357 tokens, 0 env hits
14. [https://whitestarcapital.com/companies/exclusible](https://whitestarcapital.com/companies/exclusible) — `en`, 285 tokens, 3 env hits — keywords: `environment`×2, `energy`×1
15. [https://whitestarcapital.com/perspectives](https://whitestarcapital.com/perspectives) — `en`, 1,610 tokens, 4 env hits — keywords: `sustainable`×4

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `environment` × 2
- `sustainability` × 1
- `environmental` × 1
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
