# Word Count Report: https://www.pinboxsolutions.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,181
- **env_word_count:** 11
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://pinboxsolutions.com/](https://pinboxsolutions.com/)

## Sources cited (pages crawled)

1. [https://pinboxsolutions.com/](https://pinboxsolutions.com/) — `en`, 1,609 tokens, 5 env hits — keywords: `sustainable`×5
2. [https://pinboxsolutions.com/about-us/sdg2030](https://pinboxsolutions.com/about-us/sdg2030) — `en`, 438 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
3. [https://pinboxsolutions.com/about-us/core-team](https://pinboxsolutions.com/about-us/core-team) — `en`, 258 tokens, 0 env hits
4. [https://pinboxsolutions.com/about-us/partners](https://pinboxsolutions.com/about-us/partners) — `en`, 70 tokens, 0 env hits
5. [https://pinboxsolutions.com/where-we-work/latin-america](https://pinboxsolutions.com/where-we-work/latin-america) — `en`, 439 tokens, 0 env hits
6. [https://pinboxsolutions.com/resources/toolkit](https://pinboxsolutions.com/resources/toolkit) — `en`, 186 tokens, 0 env hits
7. [https://pinboxsolutions.com/pinbox-model](https://pinboxsolutions.com/pinbox-model) — `en`, 759 tokens, 0 env hits
8. [https://pinboxsolutions.com/pensiontech/advantages](https://pinboxsolutions.com/pensiontech/advantages) — `en`, 218 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://pinboxsolutions.com/where-we-work/africa](https://pinboxsolutions.com/where-we-work/africa) — `en`, 641 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
10. [https://pinboxsolutions.com/where-we-work/asia](https://pinboxsolutions.com/where-we-work/asia) — `en`, 698 tokens, 0 env hits
11. [https://pinboxsolutions.com/resources/videos](https://pinboxsolutions.com/resources/videos) — `en`, 1,317 tokens, 0 env hits
12. [https://pinboxsolutions.com/resources/media](https://pinboxsolutions.com/resources/media) — `en`, 409 tokens, 0 env hits
13. [https://pinboxsolutions.com/pinbox/pinbox-model](https://pinboxsolutions.com/pinbox/pinbox-model) — `en`, 759 tokens, 0 env hits
14. [https://pinboxsolutions.com/resources/reports](https://pinboxsolutions.com/resources/reports) — `en`, 187 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://pinboxsolutions.com/where-we-work/overview](https://pinboxsolutions.com/where-we-work/overview) — `en`, 193 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `sustainability` × 2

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
