# Word Count Report: https://www.moonwhale.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,941
- **env_word_count:** 17
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://moonwhale.capital/](https://moonwhale.capital/)

## Sources cited (pages crawled)

1. [https://moonwhale.capital/](https://moonwhale.capital/) — `en`, 906 tokens, 4 env hits — keywords: `energy`×1, `preserve`×1, `preservation`×1, `sustainable`×1
2. [https://moonwhale.capital/about/team](https://moonwhale.capital/about/team) — `en`, 132 tokens, 0 env hits
3. [https://moonwhale.capital/about](https://moonwhale.capital/about) — `en`, 639 tokens, 3 env hits — keywords: `energy`×2, `climate`×1
4. [https://moonwhale.capital/socially-responsible-investing](https://moonwhale.capital/socially-responsible-investing) — `en`, 532 tokens, 3 env hits — keywords: `carbon`×1, `emissions`×1, `environmental`×1
5. [https://moonwhale.capital/social-impact-portfolio](https://moonwhale.capital/social-impact-portfolio) — `en`, 153 tokens, 0 env hits
6. [https://moonwhale.capital/climate-impact-portfolio](https://moonwhale.capital/climate-impact-portfolio) — `en`, 153 tokens, 1 env hits — keywords: `climate`×1
7. [https://moonwhale.capital/broad-impact-portfolio](https://moonwhale.capital/broad-impact-portfolio) — `en`, 153 tokens, 0 env hits
8. [https://moonwhale.capital/crypto-sustainable](https://moonwhale.capital/crypto-sustainable) — `en`, 46 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://moonwhale.capital/about/testimonials](https://moonwhale.capital/about/testimonials) — `mixed`, 838 tokens, 0 env hits
10. [https://moonwhale.capital/about/history](https://moonwhale.capital/about/history) — `en`, 973 tokens, 1 env hits — keywords: `climate`×1
11. [https://moonwhale.capital/about/clients](https://moonwhale.capital/about/clients) — `en`, 122 tokens, 0 env hits
12. [https://moonwhale.capital/about/single-service](https://moonwhale.capital/about/single-service) — `?`, 0 tokens, 0 env hits
13. [https://moonwhale.capital/portfolio-options](https://moonwhale.capital/portfolio-options) — `en`, 588 tokens, 4 env hits — keywords: `carbon`×1, `emissions`×1, `energy`×1, `environmental`×1
14. [https://moonwhale.capital/invest](https://moonwhale.capital/invest) — `en`, 36 tokens, 0 env hits
15. [https://moonwhale.capital/reit-fund](https://moonwhale.capital/reit-fund) — `en`, 670 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `climate` × 3
- `sustainable` × 2
- `carbon` × 2
- `emissions` × 2
- `environmental` × 2
- `preserve` × 1
- `preservation` × 1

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
