# Word Count Report: https://www.2050cap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,798
- **env_word_count:** 17
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://2050cap.com/](https://2050cap.com/)

## Sources cited (pages crawled)

1. [https://2050cap.com/](https://2050cap.com/) — `en`, 155 tokens, 0 env hits
2. [https://2050cap.com/thesis](https://2050cap.com/thesis) — `en`, 552 tokens, 1 env hits — keywords: `energy`×1
3. [https://2050cap.com/blog](https://2050cap.com/blog) — `en`, 172 tokens, 2 env hits — keywords: `environment`×1, `waste`×1
4. [https://2050cap.com/portfolio](https://2050cap.com/portfolio) — `en`, 196 tokens, 0 env hits
5. [https://2050cap.com/team](https://2050cap.com/team) — `en`, 1,233 tokens, 4 env hits — keywords: `energy`×3, `sustainable`×1
6. [https://2050cap.com/news](https://2050cap.com/news) — `en`, 575 tokens, 0 env hits
7. [https://2050cap.com/blogs/learnings-unsuccessful-dds-deal-economics-matter](https://2050cap.com/blogs/learnings-unsuccessful-dds-deal-economics-matter) — `en`, 441 tokens, 0 env hits
8. [https://2050cap.com/blogs/deal-opportunities-stormy-weather](https://2050cap.com/blogs/deal-opportunities-stormy-weather) — `en`, 1,592 tokens, 5 env hits — keywords: `waters`×3, `environment`×2
9. [https://2050cap.com/blogs/a-note-founder-discipline-character](https://2050cap.com/blogs/a-note-founder-discipline-character) — `en`, 569 tokens, 2 env hits — keywords: `wasted`×1, `waste`×1
10. [https://2050cap.com/blogs/learnings-unsuccessful-dds-stick-fundamentals](https://2050cap.com/blogs/learnings-unsuccessful-dds-stick-fundamentals) — `en`, 404 tokens, 0 env hits
11. [https://2050cap.com/blogs/learnings-unsuccessful-dds-deal-timing](https://2050cap.com/blogs/learnings-unsuccessful-dds-deal-timing) — `en`, 417 tokens, 0 env hits
12. [https://2050cap.com/blogs/learnings-unsuccessful-dds-true-expert-advice](https://2050cap.com/blogs/learnings-unsuccessful-dds-true-expert-advice) — `en`, 280 tokens, 0 env hits
13. [https://2050cap.com/blogs/cherchez-la-tech-how-spot-google-today](https://2050cap.com/blogs/cherchez-la-tech-how-spot-google-today) — `en`, 1,906 tokens, 2 env hits — keywords: `eroding`×1, `environment`×1
14. [https://2050cap.com/blogs/thoughts-future-mobility](https://2050cap.com/blogs/thoughts-future-mobility) — `en`, 280 tokens, 1 env hits — keywords: `environment`×1
15. [https://2050cap.com/portfolio/2](https://2050cap.com/portfolio/2) — `en`, 26 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `energy` × 4
- `waters` × 3
- `waste` × 2
- `sustainable` × 1
- `wasted` × 1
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
