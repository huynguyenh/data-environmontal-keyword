# Word Count Report: https://nafas.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,995
- **env_word_count:** 591
- **env_orientation_raw:** 4.22%

## Multi-language alternates declared by site

- `en` → [https://nafas.com/](https://nafas.com/)

## Sources cited (pages crawled)

1. [https://nafas.com/](https://nafas.com/) — `en`, 1,235 tokens, 52 env hits — keywords: `air`×34, `polluted`×6, `environment`×6, `purification`×3, `pollutants`×3
2. [https://nafas.com/about-us](https://nafas.com/about-us) — `en`, 509 tokens, 11 env hits — keywords: `pollution`×3, `pollutant`×3, `environments`×3, `air`×2
3. [https://nafas.com/qa-ar/about-us](https://nafas.com/qa-ar/about-us) — `da`, 201 tokens, 1 env hits — keywords: `air`×1
4. [https://nafas.com/ae-ar/about-us](https://nafas.com/ae-ar/about-us) — `da`, 204 tokens, 1 env hits — keywords: `air`×1
5. [https://nafas.com/id-en/about-us](https://nafas.com/id-en/about-us) — `en`, 513 tokens, 10 env hits — keywords: `pollution`×3, `pollutant`×3, `environments`×3, `air`×1
6. [https://nafas.com/id-id/about-us](https://nafas.com/id-id/about-us) — `id`, 496 tokens, 1 env hits — keywords: `air`×1
7. [https://nafas.com/qa-en/about-us](https://nafas.com/qa-en/about-us) — `en`, 483 tokens, 10 env hits — keywords: `pollution`×3, `pollutant`×3, `environments`×3, `air`×1
8. [https://nafas.com/ae-en/about-us](https://nafas.com/ae-en/about-us) — `en`, 485 tokens, 10 env hits — keywords: `pollution`×3, `pollutant`×3, `environments`×3, `air`×1
9. [https://nafas.com/business](https://nafas.com/business) — `en`, 1,659 tokens, 101 env hits — keywords: `air`×86, `pollution`×11, `environment`×4
10. [https://nafas.com/foundation](https://nafas.com/foundation) — `en`, 2,653 tokens, 137 env hits — keywords: `air`×115, `pollution`×10, `sustainability`×5, `polluted`×4, `environments`×3
11. [https://nafas.com/newsroom](https://nafas.com/newsroom) — `en`, 362 tokens, 10 env hits — keywords: `air`×7, `environments`×3
12. [https://nafas.com/residential](https://nafas.com/residential) — `en`, 2,768 tokens, 177 env hits — keywords: `air`×120, `pollution`×15, `purifiers`×9, `environment`×4, `purifier`×4, `energy`×4, `sustainable`×4, `waste`×4, `carbon`×4, `emissions`×4, `polluted`×3, `pollutants`×2
13. [https://nafas.com/qa-ar](https://nafas.com/qa-ar) — `da`, 610 tokens, 9 env hits — keywords: `air`×9
14. [https://nafas.com/ae-ar](https://nafas.com/ae-ar) — `da`, 577 tokens, 9 env hits — keywords: `air`×9
15. [https://nafas.com/id-en](https://nafas.com/id-en) — `en`, 1,240 tokens, 52 env hits — keywords: `air`×34, `polluted`×6, `environment`×6, `purification`×3, `pollutants`×3

## Env-word breakdown (matched, in original language)

- `air` × 422
- `pollution` × 48
- `environment` × 20
- `polluted` × 19
- `environments` × 18
- `pollutant` × 12
- `purifiers` × 9
- `pollutants` × 8
- `purification` × 6
- `sustainability` × 5
- `purifier` × 4
- `energy` × 4
- `sustainable` × 4
- `waste` × 4
- `carbon` × 4
- `emissions` × 4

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
