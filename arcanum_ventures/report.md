# Word Count Report: https://www.arcanum.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,767
- **env_word_count:** 15
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://arcanum.ventures/](https://arcanum.ventures/)

## Sources cited (pages crawled)

1. [https://arcanum.ventures/](https://arcanum.ventures/) — `en`, 99 tokens, 0 env hits
2. [https://arcanum.ventures/aboutus](https://arcanum.ventures/aboutus) — `en`, 720 tokens, 2 env hits — keywords: `energy`×1, `environments`×1
3. [https://arcanum.ventures/services](https://arcanum.ventures/services) — `en`, 915 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
4. [https://arcanum.ventures/workwithusform](https://arcanum.ventures/workwithusform) — `en`, 99 tokens, 0 env hits
5. [https://arcanum.ventures/clientportfolio](https://arcanum.ventures/clientportfolio) — `en`, 1,898 tokens, 6 env hits — keywords: `sustainable`×4, `climate`×2
6. [https://arcanum.ventures/media-center](https://arcanum.ventures/media-center) — `en`, 643 tokens, 1 env hits — keywords: `climate`×1
7. [https://arcanum.ventures/services-form](https://arcanum.ventures/services-form) — `en`, 118 tokens, 0 env hits
8. [https://arcanum.ventures/token-economics-services](https://arcanum.ventures/token-economics-services) — `en`, 87 tokens, 0 env hits
9. [https://arcanum.ventures/investor-alliance-form](https://arcanum.ventures/investor-alliance-form) — `en`, 108 tokens, 0 env hits
10. [https://arcanum.ventures/token-economics](https://arcanum.ventures/token-economics) — `en`, 1,620 tokens, 3 env hits — keywords: `sustainable`×1, `climate`×1, `sustainability`×1
11. [https://arcanum.ventures/boom-room-form](https://arcanum.ventures/boom-room-form) — `en`, 129 tokens, 0 env hits
12. [https://arcanum.ventures/all-videos](https://arcanum.ventures/all-videos) — `en`, 318 tokens, 0 env hits
13. [https://arcanum.ventures/all-articles](https://arcanum.ventures/all-articles) — `en`, 324 tokens, 0 env hits
14. [https://arcanum.ventures/categories/investment](https://arcanum.ventures/categories/investment) — `en`, 338 tokens, 0 env hits
15. [https://arcanum.ventures/categories/partnerships](https://arcanum.ventures/categories/partnerships) — `en`, 351 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `climate` × 4
- `sustainability` × 3
- `energy` × 1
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
