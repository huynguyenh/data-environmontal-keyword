# Word Count Report: https://investbanq.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,217
- **env_word_count:** 41
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://investbanq.com/](https://investbanq.com/)

## Sources cited (pages crawled)

1. [https://investbanq.com/](https://investbanq.com/) — `en`, 263 tokens, 1 env hits — keywords: `environment`×1
2. [https://investbanq.com/about](https://investbanq.com/about) — `en`, 107 tokens, 0 env hits
3. [https://investbanq.com/developers](https://investbanq.com/developers) — `en`, 17 tokens, 0 env hits
4. [https://investbanq.com/b2c](https://investbanq.com/b2c) — `en`, 424 tokens, 0 env hits
5. [https://investbanq.com/ai-parser](https://investbanq.com/ai-parser) — `en`, 4 tokens, 0 env hits
6. [https://investbanq.com/b2b](https://investbanq.com/b2b) — `en`, 348 tokens, 0 env hits
7. [https://investbanq.com/news](https://investbanq.com/news) — `en`, 7,117 tokens, 7 env hits — keywords: `water`×1, `preserve`×1, `energy`×1, `waters`×1, `preserving`×1, `climate`×1, `sustainable`×1
8. [https://investbanq.com/reset-password](https://investbanq.com/reset-password) — `en`, 17 tokens, 0 env hits
9. [https://investbanq.com/news/-weekly-market-report-april-13](https://investbanq.com/news/-weekly-market-report-april-13) — `en`, 1,472 tokens, 4 env hits — keywords: `energy`×4
10. [https://investbanq.com/news/investbanq-insider-april-2026](https://investbanq.com/news/investbanq-insider-april-2026) — `en`, 1,761 tokens, 5 env hits — keywords: `environment`×3, `preservation`×1, `environments`×1
11. [https://investbanq.com/news/weekly-market-report-april-6](https://investbanq.com/news/weekly-market-report-april-6) — `en`, 1,295 tokens, 5 env hits — keywords: `energy`×5
12. [https://investbanq.com/news/weekly-market-report-march-30](https://investbanq.com/news/weekly-market-report-march-30) — `en`, 1,268 tokens, 4 env hits — keywords: `energy`×3, `eroding`×1
13. [https://investbanq.com/news/weekly-market-report-march-16](https://investbanq.com/news/weekly-market-report-march-16) — `en`, 1,429 tokens, 7 env hits — keywords: `energy`×5, `erode`×1, `environment`×1
14. [https://investbanq.com/news/weekly-market-report-march-10](https://investbanq.com/news/weekly-market-report-march-10) — `en`, 1,236 tokens, 3 env hits — keywords: `energy`×3
15. [https://investbanq.com/news/2026-investor-s-outlook](https://investbanq.com/news/2026-investor-s-outlook) — `en`, 1,459 tokens, 5 env hits — keywords: `energy`×4, `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 25
- `environment` × 6
- `water` × 1
- `preserve` × 1
- `waters` × 1
- `preserving` × 1
- `climate` × 1
- `sustainable` × 1
- `preservation` × 1
- `environments` × 1
- `eroding` × 1
- `erode` × 1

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
