# Word Count Report: https://www.hiveventures.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,894
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://hiveventures.io/](https://hiveventures.io/)

## Sources cited (pages crawled)

1. [https://hiveventures.io/](https://hiveventures.io/) — `en`, 277 tokens, 0 env hits
2. [https://hiveventures.io/platform](https://hiveventures.io/platform) — `en`, 89 tokens, 0 env hits
3. [https://hiveventures.io/our-approach](https://hiveventures.io/our-approach) — `en`, 217 tokens, 0 env hits
4. [https://hiveventures.io/portfolio](https://hiveventures.io/portfolio) — `en`, 148 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://hiveventures.io/galaxy2022](https://hiveventures.io/galaxy2022) — `en`, 313 tokens, 0 env hits
6. [https://hiveventures.io/portfolio-founders](https://hiveventures.io/portfolio-founders) — `en`, 102 tokens, 0 env hits
7. [https://hiveventures.io/funds](https://hiveventures.io/funds) — `en`, 85 tokens, 0 env hits
8. [https://hiveventures.io/team](https://hiveventures.io/team) — `en`, 320 tokens, 0 env hits
9. [https://hiveventures.io/open-source](https://hiveventures.io/open-source) — `en`, 143 tokens, 0 env hits
10. [https://hiveventures.io/our-story](https://hiveventures.io/our-story) — `en`, 87 tokens, 0 env hits
11. [https://hiveventures.io/funds/taiwan-ai](https://hiveventures.io/funds/taiwan-ai) — `en`, 108 tokens, 0 env hits
12. [https://hiveventures.io/funds/taiwania-hive-seasia](https://hiveventures.io/funds/taiwania-hive-seasia) — `en`, 79 tokens, 0 env hits
13. [https://hiveventures.io/community](https://hiveventures.io/community) — `en`, 343 tokens, 0 env hits
14. [https://hiveventures.io/ai-archives](https://hiveventures.io/ai-archives) — `en`, 340 tokens, 1 env hits — keywords: `energy`×1
15. [https://hiveventures.io/perspective](https://hiveventures.io/perspective) — `en`, 243 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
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
