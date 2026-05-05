# Word Count Report: https://www.meridianinno.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,779
- **env_word_count:** 6
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://meridianinno.com/](https://meridianinno.com/)
- `zh` → [https://meridianinno.com/td/%e4%b8%bb%e9%a0%81/](https://meridianinno.com/td/%e4%b8%bb%e9%a0%81/)

## Sources cited (pages crawled)

1. [https://meridianinno.com/](https://meridianinno.com/) — `en`, 572 tokens, 0 env hits
2. [https://meridianinno.com/about](https://meridianinno.com/about) — `en`, 295 tokens, 1 env hits — keywords: `energy`×1
3. [https://meridianinno.com/insightful-news/creating-a-sustainable-future-with-green-engineering-2022-asia-golden-selection-awards-series-of-events-grandly-launched](https://meridianinno.com/insightful-news/creating-a-sustainable-future-with-green-engineering-2022-asia-golden-selection-awards-series-of-events-grandly-launched) — `en`, 216 tokens, 0 env hits
4. [https://meridianinno.com/products](https://meridianinno.com/products) — `en`, 530 tokens, 0 env hits
5. [https://meridianinno.com/mi0802download-page](https://meridianinno.com/mi0802download-page) — `en`, 11 tokens, 0 env hits
6. [https://meridianinno.com/applications/automotive](https://meridianinno.com/applications/automotive) — `en`, 284 tokens, 4 env hits — keywords: `climate`×1, `conserve`×1, `conserves`×1, `energy`×1
7. [https://meridianinno.com/insightful-news/meridian-innovation-confirms-participation-at-ces-2026-2](https://meridianinno.com/insightful-news/meridian-innovation-confirms-participation-at-ces-2026-2) — `en`, 141 tokens, 0 env hits
8. [https://meridianinno.com/insightful-news/meridian-innovation-secures-us12-5-million-in-funding-from-strategic-partner](https://meridianinno.com/insightful-news/meridian-innovation-secures-us12-5-million-in-funding-from-strategic-partner) — `en`, 202 tokens, 0 env hits
9. [https://meridianinno.com/applications/thermal-hazard-monitoring](https://meridianinno.com/applications/thermal-hazard-monitoring) — `en`, 297 tokens, 0 env hits
10. [https://meridianinno.com/mi1602-download-page](https://meridianinno.com/mi1602-download-page) — `en`, 11 tokens, 0 env hits
11. [https://meridianinno.com/shop](https://meridianinno.com/shop) — `en`, 103 tokens, 0 env hits
12. [https://meridianinno.com/applications/babymonitoring](https://meridianinno.com/applications/babymonitoring) — `en`, 273 tokens, 1 env hits — keywords: `environment`×1
13. [https://meridianinno.com/insightful-news](https://meridianinno.com/insightful-news) — `en`, 339 tokens, 0 env hits
14. [https://meridianinno.com/applications/anti-spoofing](https://meridianinno.com/applications/anti-spoofing) — `en`, 311 tokens, 0 env hits
15. [https://meridianinno.com/insightful-news/meridian-innovations-cheetah-thermal-imaging-sensor-wins-2025-ee-awards-asia-best-sensor-of-the-year](https://meridianinno.com/insightful-news/meridian-innovations-cheetah-thermal-imaging-sensor-wins-2025-ee-awards-asia-best-sensor-of-the-year) — `en`, 194 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `climate` × 1
- `conserve` × 1
- `conserves` × 1
- `environment` × 1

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
