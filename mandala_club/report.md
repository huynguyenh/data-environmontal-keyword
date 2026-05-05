# Word Count Report: https://www.mandala.club

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,731
- **env_word_count:** 19
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://mandala.club/](https://mandala.club/)

## Sources cited (pages crawled)

1. [https://mandala.club/](https://mandala.club/) — `en`, 2,409 tokens, 10 env hits — keywords: `energy`×4, `natural`×2, `sustainability`×1, `environments`×1, `environment`×1, `sustainable`×1
2. [https://mandala.club/about](https://mandala.club/about) — `en`, 408 tokens, 2 env hits — keywords: `sustainability`×1, `preserving`×1
3. [https://mandala.club/private-events](https://mandala.club/private-events) — `en`, 884 tokens, 1 env hits — keywords: `energy`×1
4. [https://mandala.club/events](https://mandala.club/events) — `en`, 476 tokens, 1 env hits — keywords: `preserving`×1
5. [https://mandala.club/membership](https://mandala.club/membership) — `en`, 507 tokens, 1 env hits — keywords: `environments`×1
6. [https://mandala.club/mandalaracquetclub](https://mandala.club/mandalaracquetclub) — `en`, 366 tokens, 0 env hits
7. [https://mandala.club/mandala-mansion](https://mandala.club/mandala-mansion) — `en`, 178 tokens, 0 env hits
8. [https://mandala.club/cultural-calendar](https://mandala.club/cultural-calendar) — `en`, 746 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
9. [https://mandala.club/sstnblty](https://mandala.club/sstnblty) — `id`, 2 tokens, 0 env hits
10. [https://mandala.club/residences/residences](https://mandala.club/residences/residences) — `en`, 174 tokens, 0 env hits
11. [https://mandala.club/residences/the-rocks](https://mandala.club/residences/the-rocks) — `en`, 160 tokens, 0 env hits
12. [https://mandala.club/residences/cliffhouse](https://mandala.club/residences/cliffhouse) — `en`, 161 tokens, 0 env hits
13. [https://mandala.club/residences/the-oasis](https://mandala.club/residences/the-oasis) — `en`, 179 tokens, 0 env hits
14. [https://mandala.club/stay](https://mandala.club/stay) — `en`, 189 tokens, 0 env hits
15. [https://mandala.club/clubs](https://mandala.club/clubs) — `en`, 892 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainability` × 3
- `sustainable` × 3
- `environments` × 2
- `natural` × 2
- `preserving` × 2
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
