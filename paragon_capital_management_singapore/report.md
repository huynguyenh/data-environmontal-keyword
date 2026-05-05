# Word Count Report: https://www.paragoncapital.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,079
- **env_word_count:** 6
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://paragoncapital.sg/](https://paragoncapital.sg/)

## Sources cited (pages crawled)

1. [https://paragoncapital.sg/](https://paragoncapital.sg/) — `en`, 961 tokens, 2 env hits — keywords: `sustainable`×1, `preserve`×1
2. [https://paragoncapital.sg/about-us](https://paragoncapital.sg/about-us) — `en`, 79 tokens, 0 env hits
3. [https://paragoncapital.sg/services](https://paragoncapital.sg/services) — `en`, 286 tokens, 1 env hits — keywords: `preservation`×1
4. [https://paragoncapital.sg/services/fund-management](https://paragoncapital.sg/services/fund-management) — `en`, 38 tokens, 0 env hits
5. [https://paragoncapital.sg/services/family-succession-advisory](https://paragoncapital.sg/services/family-succession-advisory) — `en`, 40 tokens, 0 env hits
6. [https://paragoncapital.sg/services/investment-advisory](https://paragoncapital.sg/services/investment-advisory) — `en`, 119 tokens, 0 env hits
7. [https://paragoncapital.sg/services/portfolio-management](https://paragoncapital.sg/services/portfolio-management) — `en`, 38 tokens, 0 env hits
8. [https://paragoncapital.sg/Services](https://paragoncapital.sg/Services) — `en`, 286 tokens, 1 env hits — keywords: `preservation`×1
9. [https://paragoncapital.sg/our-story-approach-team](https://paragoncapital.sg/our-story-approach-team) — `en`, 42 tokens, 0 env hits
10. [https://paragoncapital.sg/services/private-equity-corporate-advisory](https://paragoncapital.sg/services/private-equity-corporate-advisory) — `en`, 42 tokens, 0 env hits
11. [https://paragoncapital.sg/our-team](https://paragoncapital.sg/our-team) — `en`, 536 tokens, 2 env hits — keywords: `sustainable`×1, `preserve`×1
12. [https://paragoncapital.sg/sage](https://paragoncapital.sg/sage) — `en`, 172 tokens, 0 env hits
13. [https://paragoncapital.sg/paragon-alpha-i](https://paragoncapital.sg/paragon-alpha-i) — `en`, 168 tokens, 0 env hits
14. [https://paragoncapital.sg/funds](https://paragoncapital.sg/funds) — `en`, 69 tokens, 0 env hits
15. [https://paragoncapital.sg/news-events](https://paragoncapital.sg/news-events) — `en`, 203 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `preserve` × 2
- `preservation` × 2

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
