# Word Count Report: https://www.blueprint.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,370
- **env_word_count:** 37
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://blueprint.vc/](https://blueprint.vc/)

## Sources cited (pages crawled)

1. [https://blueprint.vc/](https://blueprint.vc/) — `en`, 1,205 tokens, 4 env hits — keywords: `sustainability`×2, `natural`×1, `waters`×1
2. [https://blueprint.vc/approach](https://blueprint.vc/approach) — `en`, 354 tokens, 0 env hits
3. [https://blueprint.vc/portfolio](https://blueprint.vc/portfolio) — `en`, 790 tokens, 3 env hits — keywords: `natural`×1, `sustainability`×1, `waters`×1
4. [https://blueprint.vc/team](https://blueprint.vc/team) — `en`, 591 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
5. [https://blueprint.vc/perspectives](https://blueprint.vc/perspectives) — `en`, 477 tokens, 0 env hits
6. [https://blueprint.vc/blog/blueprint-brand-value-score-framework](https://blueprint.vc/blog/blueprint-brand-value-score-framework) — `en`, 1,369 tokens, 0 env hits
7. [https://blueprint.vc/blog/the-future-of-care-realities-modern-family-life](https://blueprint.vc/blog/the-future-of-care-realities-modern-family-life) — `en`, 1,691 tokens, 1 env hits — keywords: `preserve`×1
8. [https://blueprint.vc/blog/the-solo-economy-your-mother-s-greatest-lamentation-or-is-it-](https://blueprint.vc/blog/the-solo-economy-your-mother-s-greatest-lamentation-or-is-it-) — `en`, 1,807 tokens, 0 env hits
9. [https://blueprint.vc/blog/affordable-indulgence-is-the-new-luxury](https://blueprint.vc/blog/affordable-indulgence-is-the-new-luxury) — `en`, 1,101 tokens, 2 env hits — keywords: `environments`×1, `preserving`×1
10. [https://blueprint.vc/blog/southeast-asian-healthcare-trends-in-2025](https://blueprint.vc/blog/southeast-asian-healthcare-trends-in-2025) — `en`, 1,219 tokens, 0 env hits
11. [https://blueprint.vc/blog/young-urban-consumers-are-trading-up](https://blueprint.vc/blog/young-urban-consumers-are-trading-up) — `en`, 1,273 tokens, 16 env hits — keywords: `environmental`×5, `sustainable`×3, `natural`×2, `recycled`×2, `environment`×1, `recyclable`×1, `sustainability`×1, `eco-friendly`×1
12. [https://blueprint.vc/blog/the-state-of-skincare-in-southeast-asia](https://blueprint.vc/blog/the-state-of-skincare-in-southeast-asia) — `en`, 1,670 tokens, 0 env hits
13. [https://blueprint.vc/blog/how-the-blueprint-brand-value-score-works-apple](https://blueprint.vc/blog/how-the-blueprint-brand-value-score-works-apple) — `en`, 900 tokens, 2 env hits — keywords: `sustainability`×2
14. [https://blueprint.vc/blog/brand-value-the-gamechanger-and-a-critical-intangible-asset](https://blueprint.vc/blog/brand-value-the-gamechanger-and-a-critical-intangible-asset) — `en`, 923 tokens, 7 env hits — keywords: `water`×4, `energy`×1, `sustainability`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 7
- `environmental` × 6
- `natural` × 4
- `water` × 4
- `sustainable` × 3
- `waters` × 2
- `environment` × 2
- `environments` × 2
- `recycled` × 2
- `preserve` × 1
- `preserving` × 1
- `recyclable` × 1
- `eco-friendly` × 1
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
