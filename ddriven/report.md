# Word Count Report: https://www.ddriven.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,661
- **env_word_count:** 17
- **env_orientation_raw:** 0.22%

## Sources cited (pages crawled)

1. [https://ddriven.io/](https://ddriven.io/) — `en`, 527 tokens, 0 env hits
2. [https://ddriven.io/about-us](https://ddriven.io/about-us) — `en`, 294 tokens, 0 env hits
3. [https://ddriven.io/post/iiot-market-its-impacts](https://ddriven.io/post/iiot-market-its-impacts) — `en`, 1,185 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
4. [https://ddriven.io/unlsh-platform](https://ddriven.io/unlsh-platform) — `en`, 267 tokens, 0 env hits
5. [https://ddriven.io/events](https://ddriven.io/events) — `en`, 135 tokens, 0 env hits
6. [https://ddriven.io/post/operations-digitalization-the-hydrocarbon-industry](https://ddriven.io/post/operations-digitalization-the-hydrocarbon-industry) — `en`, 1,220 tokens, 5 env hits — keywords: `energy`×3, `environment`×1, `sustainable`×1
7. [https://ddriven.io/consulting](https://ddriven.io/consulting) — `en`, 138 tokens, 1 env hits — keywords: `energy`×1
8. [https://ddriven.io/connectors](https://ddriven.io/connectors) — `en`, 608 tokens, 6 env hits — keywords: `environmental`×6
9. [https://ddriven.io/post/digital-transformation-of-disconnected-manufacturing](https://ddriven.io/post/digital-transformation-of-disconnected-manufacturing) — `en`, 746 tokens, 0 env hits
10. [https://ddriven.io/blogs](https://ddriven.io/blogs) — `en`, 907 tokens, 0 env hits
11. [https://ddriven.io/request-a-demo](https://ddriven.io/request-a-demo) — `en`, 10 tokens, 0 env hits
12. [https://ddriven.io/request-connector](https://ddriven.io/request-connector) — `mixed`, 7 tokens, 0 env hits
13. [https://ddriven.io/xhq](https://ddriven.io/xhq) — `en`, 162 tokens, 0 env hits
14. [https://ddriven.io/post/centralized-core-data-lake](https://ddriven.io/post/centralized-core-data-lake) — `en`, 653 tokens, 1 env hits — keywords: `environment`×1
15. [https://ddriven.io/post/cutting-through-the-cloud-haze](https://ddriven.io/post/cutting-through-the-cloud-haze) — `en`, 802 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `environmental` × 6
- `energy` × 5
- `environment` × 5
- `sustainable` × 1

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
