# Word Count Report: https://www.morningside.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,800
- **env_word_count:** 10
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://morningside.com/](https://morningside.com/)

## Sources cited (pages crawled)

1. [https://morningside.com/](https://morningside.com/) — `da`, 1 tokens, 0 env hits
2. [https://morningside.com/today](https://morningside.com/today) — `en`, 3 tokens, 0 env hits
3. [https://morningside.com/tomorrow](https://morningside.com/tomorrow) — `en`, 5 tokens, 1 env hits — keywords: `preservation`×1
4. [https://morningside.com/yesterday](https://morningside.com/yesterday) — `en`, 616 tokens, 0 env hits
5. [https://morningside.com/today/portfolio](https://morningside.com/today/portfolio) — `pt`, 4 tokens, 0 env hits
6. [https://morningside.com/tomorrow/philanthropy](https://morningside.com/tomorrow/philanthropy) — `en`, 7 tokens, 0 env hits
7. [https://morningside.com/tomorrow/philanthropy/supporting-science](https://morningside.com/tomorrow/philanthropy/supporting-science) — `en`, 141 tokens, 0 env hits
8. [https://morningside.com/tomorrow/philanthropy/enabling-education](https://morningside.com/tomorrow/philanthropy/enabling-education) — `en`, 564 tokens, 1 env hits — keywords: `climate`×1
9. [https://morningside.com/tomorrow/preservation](https://morningside.com/tomorrow/preservation) — `en`, 175 tokens, 6 env hits — keywords: `preservation`×3, `preserving`×1, `conservation`×1, `preserve`×1
10. [https://morningside.com/today/portfolio/venture](https://morningside.com/today/portfolio/venture) — `en`, 18 tokens, 0 env hits
11. [https://morningside.com/today/portfolio/venture/biotech](https://morningside.com/today/portfolio/venture/biotech) — `en`, 22 tokens, 0 env hits
12. [https://morningside.com/today/portfolio/venture/biotech/anti-infectives](https://morningside.com/today/portfolio/venture/biotech/anti-infectives) — `en`, 371 tokens, 0 env hits
13. [https://morningside.com/today/portfolio/venture/biotech/vaccines](https://morningside.com/today/portfolio/venture/biotech/vaccines) — `en`, 245 tokens, 1 env hits — keywords: `natural`×1
14. [https://morningside.com/today/portfolio/venture/biotech/oncology](https://morningside.com/today/portfolio/venture/biotech/oncology) — `en`, 254 tokens, 0 env hits
15. [https://morningside.com/today/portfolio/venture/biotech/immune-disorders](https://morningside.com/today/portfolio/venture/biotech/immune-disorders) — `en`, 374 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `preservation` × 4
- `natural` × 2
- `climate` × 1
- `preserving` × 1
- `conservation` × 1
- `preserve` × 1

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
