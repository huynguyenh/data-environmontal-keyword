# Word Count Report: https://www.joinef.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,805
- **env_word_count:** 102
- **env_orientation_raw:** 0.69%

## Multi-language alternates declared by site

- `en` → [https://joinef.com/](https://joinef.com/)

## Sources cited (pages crawled)

1. [https://joinef.com/](https://joinef.com/) — `en`, 972 tokens, 0 env hits
2. [https://joinef.com/esg-policy](https://joinef.com/esg-policy) — `en`, 467 tokens, 0 env hits
3. [https://joinef.com/about-us](https://joinef.com/about-us) — `en`, 1,939 tokens, 3 env hits — keywords: `carbon`×1, `emissions`×1, `air`×1
4. [https://joinef.com/about](https://joinef.com/about) — `en`, 1,939 tokens, 3 env hits — keywords: `carbon`×1, `emissions`×1, `air`×1
5. [https://joinef.com/companies/esgnie](https://joinef.com/companies/esgnie) — `en`, 1,112 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
6. [https://joinef.com/companies/esgnie?pagenum=2](https://joinef.com/companies/esgnie?pagenum=2) — `?`, 0 tokens, 0 env hits
7. [https://joinef.com/insights](https://joinef.com/insights) — `en`, 309 tokens, 0 env hits
8. [https://joinef.com/who-you-ll-meet](https://joinef.com/who-you-ll-meet) — `en`, 279 tokens, 0 env hits
9. [https://joinef.com/portfolio](https://joinef.com/portfolio) — `en`, 1,111 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
10. [https://joinef.com/companies/volt14-solutions](https://joinef.com/companies/volt14-solutions) — `en`, 1,113 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
11. [https://joinef.com/companies/the-personal-ai-company](https://joinef.com/companies/the-personal-ai-company) — `en`, 1,111 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
12. [https://joinef.com/companies/reach-industries](https://joinef.com/companies/reach-industries) — `en`, 1,113 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
13. [https://joinef.com/companies/endovision](https://joinef.com/companies/endovision) — `en`, 1,112 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
14. [https://joinef.com/companies/magic-pony-technology](https://joinef.com/companies/magic-pony-technology) — `en`, 1,114 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1
15. [https://joinef.com/companies/the-compression-company](https://joinef.com/companies/the-compression-company) — `en`, 1,114 tokens, 12 env hits — keywords: `climate`×7, `energy`×4, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `climate` × 56
- `energy` × 32
- `sustainable` × 8
- `carbon` × 2
- `emissions` × 2
- `air` × 2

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
