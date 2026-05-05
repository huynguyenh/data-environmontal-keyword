# Word Count Report: https://www.littlefarms.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,250
- **env_word_count:** 38
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://littlefarms.com/](https://littlefarms.com/)

## Sources cited (pages crawled)

1. [https://littlefarms.com/](https://littlefarms.com/) — `en`, 2,269 tokens, 4 env hits — keywords: `natural`×3, `water`×1
2. [https://littlefarms.com/about-us](https://littlefarms.com/about-us) — `en`, 884 tokens, 2 env hits — keywords: `preservatives`×1, `natural`×1
3. [https://littlefarms.com/little-bellies-roundabouts-corn-12g-604770](https://littlefarms.com/little-bellies-roundabouts-corn-12g-604770) — `en`, 394 tokens, 1 env hits — keywords: `natural`×1
4. [https://littlefarms.com/mt-bogong-walkabout-75g-601740](https://littlefarms.com/mt-bogong-walkabout-75g-601740) — `en`, 635 tokens, 5 env hits — keywords: `natural`×3, `energy`×1, `preservative`×1
5. [https://littlefarms.com/nightcap-range-walkabout-75g-601741](https://littlefarms.com/nightcap-range-walkabout-75g-601741) — `en`, 580 tokens, 3 env hits — keywords: `natural`×1, `energy`×1, `preservative`×1
6. [https://littlefarms.com/brands/chateau-la-mission](https://littlefarms.com/brands/chateau-la-mission) — `en`, 2,734 tokens, 7 env hits — keywords: `natural`×5, `water`×2
7. [https://littlefarms.com/shop-groceries/pet-products](https://littlefarms.com/shop-groceries/pet-products) — `en`, 950 tokens, 9 env hits — keywords: `natural`×7, `air`×2
8. [https://littlefarms.com/product-substitutions](https://littlefarms.com/product-substitutions) — `en`, 395 tokens, 0 env hits
9. [https://littlefarms.com/our-products](https://littlefarms.com/our-products) — `en`, 253 tokens, 2 env hits — keywords: `contamination`×1, `environment`×1
10. [https://littlefarms.com/groceries/household/cleaning-products](https://littlefarms.com/groceries/household/cleaning-products) — `en`, 665 tokens, 0 env hits
11. [https://littlefarms.com/groceries/household/cleaning-products/house](https://littlefarms.com/groceries/household/cleaning-products/house) — `en`, 356 tokens, 0 env hits
12. [https://littlefarms.com/groceries/pantry/granola-cereals/granola-muesli](https://littlefarms.com/groceries/pantry/granola-cereals/granola-muesli) — `en`, 954 tokens, 3 env hits — keywords: `natural`×2, `energy`×1
13. [https://littlefarms.com/groceries/fruit-vegetables/fruit/melons](https://littlefarms.com/groceries/fruit-vegetables/fruit/melons) — `en`, 270 tokens, 1 env hits — keywords: `watermelon`×1
14. [https://littlefarms.com/indian-ice-cream-mango-7099](https://littlefarms.com/indian-ice-cream-mango-7099) — `en`, 265 tokens, 0 env hits
15. [https://littlefarms.com/groceries/dairy-eggs/butter](https://littlefarms.com/groceries/dairy-eggs/butter) — `en`, 646 tokens, 1 env hits — keywords: `natural`×1

## Env-word breakdown (matched, in original language)

- `natural` × 24
- `water` × 3
- `energy` × 3
- `preservative` × 2
- `air` × 2
- `preservatives` × 1
- `contamination` × 1
- `environment` × 1
- `watermelon` × 1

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
