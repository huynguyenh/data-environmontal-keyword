# Word Count Report: https://www.hikevc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,213
- **env_word_count:** 1
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://hikevc.com/](https://hikevc.com/)

## Sources cited (pages crawled)

1. [https://hikevc.com/](https://hikevc.com/) — `en`, 19 tokens, 0 env hits
2. [https://hikevc.com/japanese](https://hikevc.com/japanese) — `ja`, 64 tokens, 0 env hits
3. [https://hikevc.com/english](https://hikevc.com/english) — `en`, 439 tokens, 0 env hits
4. [https://hikevc.com/blog](https://hikevc.com/blog) — `mixed`, 366 tokens, 0 env hits
5. [https://hikevc.com/events](https://hikevc.com/events) — `ja`, 113 tokens, 0 env hits
6. [https://hikevc.com/events/2018/3/8/night-hike-element](https://hikevc.com/events/2018/3/8/night-hike-element) — `ja`, 113 tokens, 0 env hits
7. [https://hikevc.com/home](https://hikevc.com/home) — `en`, 19 tokens, 0 env hits
8. [https://hikevc.com/report-past](https://hikevc.com/report-past) — `ja`, 35 tokens, 0 env hits
9. [https://hikevc.com/report-dl](https://hikevc.com/report-dl) — `ja`, 7 tokens, 0 env hits
10. [https://hikevc.com/report](https://hikevc.com/report) — `ja`, 99 tokens, 0 env hits
11. [https://hikevc.com/reportdl002](https://hikevc.com/reportdl002) — `ja`, 8 tokens, 0 env hits
12. [https://hikevc.com/new-content](https://hikevc.com/new-content) — `en`, 106 tokens, 0 env hits
13. [https://hikevc.com/news-en](https://hikevc.com/news-en) — `en`, 1,116 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://hikevc.com/news-ja](https://hikevc.com/news-ja) — `mixed`, 645 tokens, 0 env hits
15. [https://hikevc.com/korean](https://hikevc.com/korean) — `ko`, 64 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 1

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
