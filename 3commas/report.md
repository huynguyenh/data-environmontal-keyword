# Word Count Report: https://www.3commas.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,295
- **env_word_count:** 11
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://3commas.io/](https://3commas.io/)

## Sources cited (pages crawled)

1. [https://3commas.io/](https://3commas.io/) — `en`, 1,799 tokens, 0 env hits
2. [https://3commas.io/about](https://3commas.io/about) — `en`, 931 tokens, 1 env hits — keywords: `waterfront`×1
3. [https://3commas.io/about/reviews](https://3commas.io/about/reviews) — `en`, 619 tokens, 0 env hits
4. [https://3commas.io/ru/about](https://3commas.io/ru/about) — `ru`, 178 tokens, 1 env hits — keywords: `waterfront`×1
5. [https://3commas.io/zh/about](https://3commas.io/zh/about) — `en`, 201 tokens, 1 env hits — keywords: `waterfront`×1
6. [https://3commas.io/es/about](https://3commas.io/es/about) — `es`, 1,052 tokens, 1 env hits — keywords: `waterfront`×1
7. [https://3commas.io/ko/about](https://3commas.io/ko/about) — `en`, 783 tokens, 1 env hits — keywords: `waterfront`×1
8. [https://3commas.io/tr/about](https://3commas.io/tr/about) — `en`, 786 tokens, 1 env hits — keywords: `waterfront`×1
9. [https://3commas.io/br/about](https://3commas.io/br/about) — `pt`, 1,059 tokens, 1 env hits — keywords: `waterfront`×1
10. [https://3commas.io/features](https://3commas.io/features) — `en`, 1,008 tokens, 0 env hits
11. [https://3commas.io/backtesting](https://3commas.io/backtesting) — `en`, 763 tokens, 0 env hits
12. [https://3commas.io/br](https://3commas.io/br) — `pt`, 2,102 tokens, 0 env hits
13. [https://3commas.io/dogecoin-trading-bot](https://3commas.io/dogecoin-trading-bot) — `en`, 2,036 tokens, 0 env hits
14. [https://3commas.io/scalping-bot](https://3commas.io/scalping-bot) — `en`, 993 tokens, 3 env hits — keywords: `waste`×1, `environments`×1, `wasted`×1
15. [https://3commas.io/breakout-trading-bot](https://3commas.io/breakout-trading-bot) — `en`, 985 tokens, 1 env hits — keywords: `wasted`×1

## Env-word breakdown (matched, in original language)

- `waterfront` × 7
- `wasted` × 2
- `waste` × 1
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
