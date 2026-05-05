# Word Count Report: https://www.whizpace.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,452
- **env_word_count:** 8
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://whizpace.com/](https://whizpace.com/)

## Sources cited (pages crawled)

1. [https://whizpace.com/](https://whizpace.com/) — `en`, 988 tokens, 5 env hits — keywords: `preserve`×1, `air`×1, `wastage`×1, `water`×1, `fertilizers`×1
2. [https://whizpace.com/company-1](https://whizpace.com/company-1) — `en`, 740 tokens, 1 env hits — keywords: `water`×1
3. [https://whizpace.com/use-cases](https://whizpace.com/use-cases) — `en`, 312 tokens, 0 env hits
4. [https://whizpace.com/products-and-services](https://whizpace.com/products-and-services) — `en`, 355 tokens, 0 env hits
5. [https://whizpace.com/technology](https://whizpace.com/technology) — `en`, 600 tokens, 0 env hits
6. [https://whizpace.com/media-and-awards](https://whizpace.com/media-and-awards) — `en`, 2,199 tokens, 1 env hits — keywords: `water`×1
7. [https://whizpace.com/blog](https://whizpace.com/blog) — `en`, 134 tokens, 0 env hits
8. [https://whizpace.com/post/digital-regulator-regulations-on-the-fly](https://whizpace.com/post/digital-regulator-regulations-on-the-fly) — `en`, 776 tokens, 0 env hits
9. [https://whizpace.com/post/is-totally-unoccupied-tv-band-considered-tv-white-space](https://whizpace.com/post/is-totally-unoccupied-tv-band-considered-tv-white-space) — `en`, 510 tokens, 1 env hits — keywords: `natural`×1
10. [https://whizpace.com/post/what-is-tv-white-space-myth-and-truth-explained](https://whizpace.com/post/what-is-tv-white-space-myth-and-truth-explained) — `en`, 815 tokens, 0 env hits
11. [https://whizpace.com/blank-1](https://whizpace.com/blank-1) — `en`, 13 tokens, 0 env hits
12. [https://whizpace.com/staff](https://whizpace.com/staff) — `en`, 10 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 3
- `preserve` × 1
- `air` × 1
- `wastage` × 1
- `fertilizers` × 1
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
