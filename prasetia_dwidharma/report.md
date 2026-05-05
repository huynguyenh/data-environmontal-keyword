# Word Count Report: https://prasetia.co.id

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,563
- **env_word_count:** 8
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://prasetia.co.id/new](https://prasetia.co.id/new)

## Sources cited (pages crawled)

1. [https://prasetia.co.id/new](https://prasetia.co.id/new) — `en`, 184 tokens, 0 env hits
2. [https://prasetia.co.id/new/about](https://prasetia.co.id/new/about) — `en`, 193 tokens, 0 env hits
3. [https://prasetia.co.id/about](https://prasetia.co.id/about) — `?`, 0 tokens, 0 env hits
4. [https://prasetia.co.id/new/core-value](https://prasetia.co.id/new/core-value) — `id`, 189 tokens, 0 env hits
5. [https://prasetia.co.id/new/tattile](https://prasetia.co.id/new/tattile) — `en`, 197 tokens, 1 env hits — keywords: `emission`×1
6. [https://prasetia.co.id/new/call-center-outsourcing](https://prasetia.co.id/new/call-center-outsourcing) — `en`, 86 tokens, 0 env hits
7. [https://prasetia.co.id/new/audra](https://prasetia.co.id/new/audra) — `en`, 270 tokens, 0 env hits
8. [https://prasetia.co.id/new/pulse](https://prasetia.co.id/new/pulse) — `en`, 176 tokens, 0 env hits
9. [https://prasetia.co.id/new/qontak](https://prasetia.co.id/new/qontak) — `en`, 146 tokens, 0 env hits
10. [https://prasetia.co.id/](https://prasetia.co.id/) — `en`, 184 tokens, 0 env hits
11. [https://prasetia.co.id/new/netsuite](https://prasetia.co.id/new/netsuite) — `?`, 0 tokens, 0 env hits
12. [https://prasetia.co.id/new/code-of-conduct](https://prasetia.co.id/new/code-of-conduct) — `id`, 119 tokens, 0 env hits
13. [https://prasetia.co.id/new/ict/lark](https://prasetia.co.id/new/ict/lark) — `en`, 162 tokens, 0 env hits
14. [https://prasetia.co.id/new/bladon](https://prasetia.co.id/new/bladon) — `en`, 479 tokens, 7 env hits — keywords: `emissions`×3, `environmental`×1, `pollution`×1, `air`×1, `energy`×1
15. [https://prasetia.co.id/new/technogym](https://prasetia.co.id/new/technogym) — `en`, 178 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 3
- `emission` × 1
- `environmental` × 1
- `pollution` × 1
- `air` × 1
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
