# Word Count Report: https://www.eternacapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 18,879
- **env_word_count:** 8
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://eternacapital.com/](https://eternacapital.com/) — `en`, 156 tokens, 0 env hits
2. [https://eternacapital.com/about](https://eternacapital.com/about) — `en`, 264 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://eternacapital.com/portfolio](https://eternacapital.com/portfolio) — `en`, 267 tokens, 0 env hits
4. [https://eternacapital.com/news](https://eternacapital.com/news) — `en`, 5,568 tokens, 0 env hits
5. [https://eternacapital.com/news/eterna-s-insights---march-2026](https://eternacapital.com/news/eterna-s-insights---march-2026) — `en`, 782 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://eternacapital.com/news/eterna-s-insights---february-2026](https://eternacapital.com/news/eterna-s-insights---february-2026) — `en`, 1,025 tokens, 1 env hits — keywords: `environments`×1
7. [https://eternacapital.com/news/eterna-s-insights---january-2026](https://eternacapital.com/news/eterna-s-insights---january-2026) — `en`, 1,154 tokens, 0 env hits
8. [https://eternacapital.com/news/eterna-s-insights---december-2025](https://eternacapital.com/news/eterna-s-insights---december-2025) — `en`, 1,120 tokens, 0 env hits
9. [https://eternacapital.com/news/eterna-s-insights---november-2025](https://eternacapital.com/news/eterna-s-insights---november-2025) — `en`, 1,052 tokens, 0 env hits
10. [https://eternacapital.com/news/eterna-s-insights---october-2025](https://eternacapital.com/news/eterna-s-insights---october-2025) — `en`, 1,096 tokens, 1 env hits — keywords: `climate`×1
11. [https://eternacapital.com/news/eterna-s-insights-september-2025](https://eternacapital.com/news/eterna-s-insights-september-2025) — `en`, 1,220 tokens, 1 env hits — keywords: `energy`×1
12. [https://eternacapital.com/news/eterna-s-insights-august-2025](https://eternacapital.com/news/eterna-s-insights-august-2025) — `en`, 1,236 tokens, 0 env hits
13. [https://eternacapital.com/news/eterna-s-insights-july-2025](https://eternacapital.com/news/eterna-s-insights-july-2025) — `en`, 1,067 tokens, 1 env hits — keywords: `environment`×1
14. [https://eternacapital.com/news/eterna-s-insights-june-2025](https://eternacapital.com/news/eterna-s-insights-june-2025) — `en`, 1,588 tokens, 1 env hits — keywords: `watershed`×1
15. [https://eternacapital.com/news/eterna-s-insights-may-2025](https://eternacapital.com/news/eterna-s-insights-may-2025) — `en`, 1,284 tokens, 1 env hits — keywords: `eroding`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environments` × 1
- `climate` × 1
- `energy` × 1
- `environment` × 1
- `watershed` × 1
- `eroding` × 1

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
