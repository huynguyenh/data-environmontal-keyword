# Word Count Report: https://www.c.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,388
- **env_word_count:** 8
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://c.capital/](https://c.capital/)

## Sources cited (pages crawled)

1. [https://c.capital/](https://c.capital/) — `en`, 1,036 tokens, 0 env hits
2. [https://c.capital/portfolio](https://c.capital/portfolio) — `en`, 2,012 tokens, 4 env hits — keywords: `energy`×4
3. [https://c.capital/team](https://c.capital/team) — `en`, 709 tokens, 0 env hits
4. [https://c.capital/news](https://c.capital/news) — `en`, 7,011 tokens, 2 env hits — keywords: `sustainable`×2
5. [https://c.capital/portfolio/agilink](https://c.capital/portfolio/agilink) — `en`, 198 tokens, 0 env hits
6. [https://c.capital/portfolio/noematrix](https://c.capital/portfolio/noematrix) — `en`, 107 tokens, 0 env hits
7. [https://c.capital/portfolio/88](https://c.capital/portfolio/88) — `en`, 25 tokens, 1 env hits — keywords: `energy`×1
8. [https://c.capital/portfolio/72](https://c.capital/portfolio/72) — `en`, 26 tokens, 0 env hits
9. [https://c.capital/portfolio/71](https://c.capital/portfolio/71) — `en`, 53 tokens, 0 env hits
10. [https://c.capital/portfolio/70](https://c.capital/portfolio/70) — `en`, 54 tokens, 1 env hits — keywords: `natural`×1
11. [https://c.capital/portfolio/69](https://c.capital/portfolio/69) — `en`, 24 tokens, 0 env hits
12. [https://c.capital/portfolio/68](https://c.capital/portfolio/68) — `en`, 21 tokens, 0 env hits
13. [https://c.capital/portfolio/67](https://c.capital/portfolio/67) — `en`, 21 tokens, 0 env hits
14. [https://c.capital/portfolio/66](https://c.capital/portfolio/66) — `en`, 50 tokens, 0 env hits
15. [https://c.capital/portfolio/65](https://c.capital/portfolio/65) — `en`, 41 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `sustainable` × 2
- `natural` × 1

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
