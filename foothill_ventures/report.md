# Word Count Report: https://www.foothill.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,848
- **env_word_count:** 19
- **env_orientation_raw:** 0.21%

## Sources cited (pages crawled)

1. [https://foothill.ventures/](https://foothill.ventures/) — `en`, 605 tokens, 0 env hits
2. [https://foothill.ventures/team](https://foothill.ventures/team) — `en`, 690 tokens, 0 env hits
3. [https://foothill.ventures/portfolio](https://foothill.ventures/portfolio) — `en`, 2,726 tokens, 8 env hits — keywords: `sustainable`×2, `energy`×2, `recycling`×2, `energy-efficiency`×1, `natural`×1
4. [https://foothill.ventures/portfolio?f900f541_page=2](https://foothill.ventures/portfolio?f900f541_page=2) — `en`, 462 tokens, 1 env hits — keywords: `energy`×1
5. [https://foothill.ventures/portfolio?f900f541_page=1](https://foothill.ventures/portfolio?f900f541_page=1) — `en`, 2,726 tokens, 8 env hits — keywords: `sustainable`×2, `energy`×2, `recycling`×2, `energy-efficiency`×1, `natural`×1
6. [https://foothill.ventures/team/xuhui-shao](https://foothill.ventures/team/xuhui-shao) — `en`, 112 tokens, 0 env hits
7. [https://foothill.ventures/team/dr-jinlin-wang](https://foothill.ventures/team/dr-jinlin-wang) — `en`, 288 tokens, 0 env hits
8. [https://foothill.ventures/team/dr-michael-jin](https://foothill.ventures/team/dr-michael-jin) — `en`, 206 tokens, 0 env hits
9. [https://foothill.ventures/team/charles-ling](https://foothill.ventures/team/charles-ling) — `en`, 136 tokens, 1 env hits — keywords: `energy`×1
10. [https://foothill.ventures/team/sophia-yu](https://foothill.ventures/team/sophia-yu) — `en`, 118 tokens, 0 env hits
11. [https://foothill.ventures/team/lu-wang](https://foothill.ventures/team/lu-wang) — `en`, 115 tokens, 0 env hits
12. [https://foothill.ventures/team/phoebe](https://foothill.ventures/team/phoebe) — `en`, 148 tokens, 0 env hits
13. [https://foothill.ventures/team/theresa](https://foothill.ventures/team/theresa) — `en`, 155 tokens, 0 env hits
14. [https://foothill.ventures/team/ning](https://foothill.ventures/team/ning) — `en`, 173 tokens, 0 env hits
15. [https://foothill.ventures/team/biao](https://foothill.ventures/team/biao) — `en`, 188 tokens, 1 env hits — keywords: `toxic`×1

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainable` × 4
- `recycling` × 4
- `energy-efficiency` × 2
- `natural` × 2
- `toxic` × 1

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
