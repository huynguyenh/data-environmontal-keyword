# Word Count Report: https://www.alibabagroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,371
- **env_word_count:** 26
- **env_orientation_raw:** 0.41%

## Sources cited (pages crawled)

1. [https://alibabagroup.com/en-US](https://alibabagroup.com/en-US) — `en`, 428 tokens, 0 env hits
2. [https://alibabagroup.com/en-US/about-alibaba-businesses](https://alibabagroup.com/en-US/about-alibaba-businesses) — `en`, 235 tokens, 0 env hits
3. [https://alibabagroup.com/en-US/esg](https://alibabagroup.com/en-US/esg) — `en`, 579 tokens, 7 env hits — keywords: `environmental`×3, `carbon`×2, `sustainable`×1, `emissions`×1
4. [https://alibabagroup.com/en-US/about-alibaba](https://alibabagroup.com/en-US/about-alibaba) — `en`, 775 tokens, 0 env hits
5. [https://alibabagroup.com/en-US/esg-news-views](https://alibabagroup.com/en-US/esg-news-views) — `en`, 467 tokens, 13 env hits — keywords: `carbon`×6, `sustainable`×5, `energy`×2
6. [https://alibabagroup.com/en-US/about-alibaba-businesses-1744508703945523200](https://alibabagroup.com/en-US/about-alibaba-businesses-1744508703945523200) — `en`, 477 tokens, 0 env hits
7. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747705938191581184](https://alibabagroup.com/en-US/about-alibaba-businesses-1747705938191581184) — `en`, 330 tokens, 0 env hits
8. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747835448811585536](https://alibabagroup.com/en-US/about-alibaba-businesses-1747835448811585536) — `en`, 482 tokens, 0 env hits
9. [https://alibabagroup.com/en-US/about-alibaba-businesses-1744514231081893888](https://alibabagroup.com/en-US/about-alibaba-businesses-1744514231081893888) — `en`, 370 tokens, 0 env hits
10. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747710145393065984](https://alibabagroup.com/en-US/about-alibaba-businesses-1747710145393065984) — `en`, 360 tokens, 0 env hits
11. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747694273635024896](https://alibabagroup.com/en-US/about-alibaba-businesses-1747694273635024896) — `en`, 482 tokens, 0 env hits
12. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747081802473799680](https://alibabagroup.com/en-US/about-alibaba-businesses-1747081802473799680) — `en`, 466 tokens, 6 env hits — keywords: `carbon`×4, `recycling`×2
13. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747704957009657856](https://alibabagroup.com/en-US/about-alibaba-businesses-1747704957009657856) — `en`, 338 tokens, 0 env hits
14. [https://alibabagroup.com/en-US/about-alibaba-businesses-1747702846754652160](https://alibabagroup.com/en-US/about-alibaba-businesses-1747702846754652160) — `en`, 353 tokens, 0 env hits
15. [https://alibabagroup.com/en-US/about-alibaba-businesses-1752789467896217600](https://alibabagroup.com/en-US/about-alibaba-businesses-1752789467896217600) — `en`, 229 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 12
- `sustainable` × 6
- `environmental` × 3
- `energy` × 2
- `recycling` × 2
- `emissions` × 1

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
