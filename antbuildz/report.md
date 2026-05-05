# Word Count Report: https://www.antbuildz.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 74,180
- **env_word_count:** 63
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://antbuildz.com/](https://antbuildz.com/)

## Sources cited (pages crawled)

1. [https://antbuildz.com/](https://antbuildz.com/) — `en`, 3,872 tokens, 0 env hits
2. [https://antbuildz.com/about](https://antbuildz.com/about) — `en`, 1,327 tokens, 2 env hits — keywords: `sustainable`×1, `wasted`×1
3. [https://antbuildz.com/userguide](https://antbuildz.com/userguide) — `en`, 1,620 tokens, 0 env hits
4. [https://antbuildz.com/equipments/diesel_articulating_boomlift](https://antbuildz.com/equipments/diesel_articulating_boomlift) — `en`, 11,643 tokens, 3 env hits — keywords: `environments`×3
5. [https://antbuildz.com/equipments/test_and_measurement_instrument](https://antbuildz.com/equipments/test_and_measurement_instrument) — `en`, 5,946 tokens, 6 env hits — keywords: `energy`×3, `environmental`×3
6. [https://antbuildz.com/equipments/electric_scissor_lift](https://antbuildz.com/equipments/electric_scissor_lift) — `en`, 11,360 tokens, 14 env hits — keywords: `environments`×5, `water`×4, `emissions`×2, `environmentally`×2, `eco-friendly`×1
7. [https://antbuildz.com/cdn-cgi/l/email-protection](https://antbuildz.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
8. [https://antbuildz.com/equipments/singapore](https://antbuildz.com/equipments/singapore) — `en`, 10,462 tokens, 13 env hits — keywords: `air`×11, `energy`×2
9. [https://antbuildz.com/equipments/standard_telehandler](https://antbuildz.com/equipments/standard_telehandler) — `en`, 10,442 tokens, 3 env hits — keywords: `air`×3
10. [https://antbuildz.com/blogs/1?category=6743ec90f30027487567af86](https://antbuildz.com/blogs/1?category=6743ec90f30027487567af86) — `en`, 593 tokens, 0 env hits
11. [https://antbuildz.com/how_to_buy](https://antbuildz.com/how_to_buy) — `en`, 951 tokens, 0 env hits
12. [https://antbuildz.com/Top 10 Differences Between Antbuildz Marketplace and Web Store](https://antbuildz.com/Top 10 Differences Between Antbuildz Marketplace and Web Store) — `en`, 198 tokens, 0 env hits
13. [https://antbuildz.com/buy/aluminium_scaffolding_tower](https://antbuildz.com/buy/aluminium_scaffolding_tower) — `en`, 4,786 tokens, 10 env hits — keywords: `water`×6, `air`×2, `environments`×2
14. [https://antbuildz.com/equipments/diesel_forklift](https://antbuildz.com/equipments/diesel_forklift) — `en`, 10,975 tokens, 12 env hits — keywords: `air`×4, `environments`×3, `emissions`×2, `energy`×1, `emit`×1, `pollutants`×1
15. [https://antbuildz.com/ai?ref=%2F](https://antbuildz.com/ai?ref=%2F) — `en`, 5 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 20
- `environments` × 13
- `water` × 10
- `energy` × 6
- `emissions` × 4
- `environmental` × 3
- `environmentally` × 2
- `sustainable` × 1
- `wasted` × 1
- `eco-friendly` × 1
- `emit` × 1
- `pollutants` × 1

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
