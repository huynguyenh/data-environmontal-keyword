# Word Count Report: https://www.greenrebelfoods.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,183
- **env_word_count:** 43
- **env_orientation_raw:** 0.35%

## Multi-language alternates declared by site

- `en` → [https://greenrebelfoods.com/en-sg](https://greenrebelfoods.com/en-sg)

## Sources cited (pages crawled)

1. [https://greenrebelfoods.com/](https://greenrebelfoods.com/) — `en`, 871 tokens, 6 env hits — keywords: `emissions`×2, `energy`×2, `water`×2
2. [https://greenrebelfoods.com/pages/about-us](https://greenrebelfoods.com/pages/about-us) — `en`, 1,232 tokens, 9 env hits — keywords: `sustainable`×4, `environmental`×2, `preservatives`×1, `sustainability`×1, `climate`×1
3. [https://greenrebelfoods.com/collections/all-products](https://greenrebelfoods.com/collections/all-products) — `en`, 788 tokens, 0 env hits
4. [https://greenrebelfoods.com/products/chickn-katsu-family-pack](https://greenrebelfoods.com/products/chickn-katsu-family-pack) — `en`, 2,496 tokens, 0 env hits
5. [https://greenrebelfoods.com/products/beefless-steak-sby](https://greenrebelfoods.com/products/beefless-steak-sby) — `id`, 716 tokens, 4 env hits — keywords: `air`×4
6. [https://greenrebelfoods.com/products/beefless-rendang-sby](https://greenrebelfoods.com/products/beefless-rendang-sby) — `id`, 765 tokens, 4 env hits — keywords: `air`×4
7. [https://greenrebelfoods.com/products/green-rebel-cheeze](https://greenrebelfoods.com/products/green-rebel-cheeze) — `en`, 486 tokens, 2 env hits — keywords: `water`×1, `natural`×1
8. [https://greenrebelfoods.com/products/dairy-free-duo-sby](https://greenrebelfoods.com/products/dairy-free-duo-sby) — `en`, 588 tokens, 4 env hits — keywords: `water`×2, `natural`×2
9. [https://greenrebelfoods.com/products/beefless-rendang-heat-eat-sby](https://greenrebelfoods.com/products/beefless-rendang-heat-eat-sby) — `id`, 635 tokens, 1 env hits — keywords: `water`×1
10. [https://greenrebelfoods.com/products/cheddar-style-cheese-block-sby](https://greenrebelfoods.com/products/cheddar-style-cheese-block-sby) — `en`, 477 tokens, 2 env hits — keywords: `water`×1, `natural`×1
11. [https://greenrebelfoods.com/products/crispy-fried-chickn-bali](https://greenrebelfoods.com/products/crispy-fried-chickn-bali) — `id`, 706 tokens, 3 env hits — keywords: `air`×3
12. [https://greenrebelfoods.com/products/beefless-steak](https://greenrebelfoods.com/products/beefless-steak) — `id`, 728 tokens, 4 env hits — keywords: `air`×4
13. [https://greenrebelfoods.com/products/beefless-steak-bali](https://greenrebelfoods.com/products/beefless-steak-bali) — `id`, 717 tokens, 4 env hits — keywords: `air`×4
14. [https://greenrebelfoods.com/collections/heat-eat-products](https://greenrebelfoods.com/collections/heat-eat-products) — `en`, 712 tokens, 0 env hits
15. [https://greenrebelfoods.com/pages/food-service](https://greenrebelfoods.com/pages/food-service) — `en`, 266 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 19
- `water` × 7
- `sustainable` × 4
- `natural` × 4
- `emissions` × 2
- `energy` × 2
- `environmental` × 2
- `preservatives` × 1
- `sustainability` × 1
- `climate` × 1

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
