# Word Count Report: https://www.monadventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,943
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://monadventures.com/](https://monadventures.com/)

## Sources cited (pages crawled)

1. [https://monadventures.com/](https://monadventures.com/) — `en`, 463 tokens, 0 env hits
2. [https://monadventures.com/en/about](https://monadventures.com/en/about) — `en`, 741 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://monadventures.com/en/services](https://monadventures.com/en/services) — `en`, 490 tokens, 2 env hits — keywords: `energy`×1, `ecological`×1
4. [https://monadventures.com/en/portfolio](https://monadventures.com/en/portfolio) — `en`, 1,741 tokens, 0 env hits
5. [https://monadventures.com/en/news](https://monadventures.com/en/news) — `en`, 623 tokens, 0 env hits
6. [https://monadventures.com/en](https://monadventures.com/en) — `en`, 463 tokens, 0 env hits
7. [https://monadventures.com/en/reports/12](https://monadventures.com/en/reports/12) — `zh-cn`, 636 tokens, 0 env hits
8. [https://monadventures.com/en/team](https://monadventures.com/en/team) — `en`, 992 tokens, 2 env hits — keywords: `waterdrop`×2
9. [https://monadventures.com/en/reports/11](https://monadventures.com/en/reports/11) — `zh-cn`, 598 tokens, 0 env hits
10. [https://monadventures.com/zh](https://monadventures.com/zh) — `zh-cn`, 106 tokens, 0 env hits
11. [https://monadventures.com/zh/about](https://monadventures.com/zh/about) — `zh-cn`, 65 tokens, 0 env hits
12. [https://monadventures.com/zh/services](https://monadventures.com/zh/services) — `zh-cn`, 17 tokens, 0 env hits
13. [https://monadventures.com/zh/reports/1](https://monadventures.com/zh/reports/1) — `zh-cn`, 80 tokens, 0 env hits
14. [https://monadventures.com/zh/reports/2](https://monadventures.com/zh/reports/2) — `zh-cn`, 292 tokens, 0 env hits
15. [https://monadventures.com/reports/12](https://monadventures.com/reports/12) — `zh-cn`, 636 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterdrop` × 2
- `sustainability` × 1
- `energy` × 1
- `ecological` × 1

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
