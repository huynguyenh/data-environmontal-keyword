# Word Count Report: https://www.axilor.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,636
- **env_word_count:** 37
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://axilor.com/](https://axilor.com/)

## Sources cited (pages crawled)

1. [https://axilor.com/](https://axilor.com/) — `en`, 398 tokens, 0 env hits
2. [https://axilor.com/about](https://axilor.com/about) — `en`, 332 tokens, 0 env hits
3. [https://axilor.com/people](https://axilor.com/people) — `en`, 2,315 tokens, 12 env hits — keywords: `climate`×6, `air`×2, `pollution`×2, `energy`×1, `recycling`×1
4. [https://axilor.com/about.html](https://axilor.com/about.html) — `?`, 0 tokens, 0 env hits
5. [https://axilor.com/blog](https://axilor.com/blog) — `en`, 523 tokens, 0 env hits
6. [https://axilor.com/press](https://axilor.com/press) — `en`, 1,522 tokens, 1 env hits — keywords: `solar`×1
7. [https://axilor.com/labs](https://axilor.com/labs) — `en`, 1,056 tokens, 7 env hits — keywords: `sustainability`×1, `carbon`×1, `pollutant`×1, `water`×1, `purification`×1, `sustainable`×1, `environment`×1
8. [https://axilor.com/companies](https://axilor.com/companies) — `en`, 838 tokens, 1 env hits — keywords: `watermarks`×1
9. [https://axilor.com/investors](https://axilor.com/investors) — `en`, 77 tokens, 0 env hits
10. [https://axilor.com/portfolio](https://axilor.com/portfolio) — `en`, 769 tokens, 15 env hits — keywords: `climate`×4, `solar`×2, `water`×2, `air`×2, `energy`×2, `emitrr`×1, `pollution`×1, `recycling`×1
11. [https://axilor.com/company-jobs/prolance](https://axilor.com/company-jobs/prolance) — `en`, 192 tokens, 0 env hits
12. [https://axilor.com/company-jobs/kaagaz](https://axilor.com/company-jobs/kaagaz) — `en`, 192 tokens, 0 env hits
13. [https://axilor.com/company-jobs/kb-cols](https://axilor.com/company-jobs/kb-cols) — `en`, 194 tokens, 0 env hits
14. [https://axilor.com/company-jobs/leremitt](https://axilor.com/company-jobs/leremitt) — `?`, 0 tokens, 0 env hits
15. [https://axilor.com/company-jobs/leucine](https://axilor.com/company-jobs/leucine) — `en`, 228 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `climate` × 10
- `air` × 4
- `energy` × 3
- `pollution` × 3
- `solar` × 3
- `water` × 3
- `recycling` × 2
- `environment` × 2
- `sustainability` × 1
- `carbon` × 1
- `pollutant` × 1
- `purification` × 1
- `sustainable` × 1
- `watermarks` × 1
- `emitrr` × 1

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
