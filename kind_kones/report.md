# Word Count Report: https://www.kindkones.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 29,726
- **env_word_count:** 48
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://kindkones.com/](https://kindkones.com/)

## Sources cited (pages crawled)

1. [https://kindkones.com/](https://kindkones.com/) — `en`, 2,076 tokens, 6 env hits — keywords: `energy`×3, `natural`×3
2. [https://kindkones.com/pages/about-us](https://kindkones.com/pages/about-us) — `en`, 966 tokens, 3 env hits — keywords: `energy`×1, `natural`×1, `preservatives`×1
3. [https://kindkones.com/products/charcoal-vanilla-1](https://kindkones.com/products/charcoal-vanilla-1) — `en`, 2,053 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
4. [https://kindkones.com/products/blue-planet-1](https://kindkones.com/products/blue-planet-1) — `en`, 2,097 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
5. [https://kindkones.com/collections/all-products](https://kindkones.com/collections/all-products) — `en`, 1,638 tokens, 3 env hits — keywords: `energy`×3
6. [https://kindkones.com/products/madagascan-vanilla-bean](https://kindkones.com/products/madagascan-vanilla-bean) — `en`, 2,041 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
7. [https://kindkones.com/products/keto-black-forest](https://kindkones.com/products/keto-black-forest) — `en`, 2,050 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
8. [https://kindkones.com/products/black-forest](https://kindkones.com/products/black-forest) — `en`, 2,085 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
9. [https://kindkones.com/products/mango-raspberry-swirl](https://kindkones.com/products/mango-raspberry-swirl) — `en`, 2,051 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
10. [https://kindkones.com/products/citrus-orange-chocolate-cupcake](https://kindkones.com/products/citrus-orange-chocolate-cupcake) — `en`, 2,219 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
11. [https://kindkones.com/products/pandan-gula-melaka](https://kindkones.com/products/pandan-gula-melaka) — `en`, 2,069 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
12. [https://kindkones.com/products/keto-hazelnut-chocolate-blackberry-cake](https://kindkones.com/products/keto-hazelnut-chocolate-blackberry-cake) — `en`, 2,040 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
13. [https://kindkones.com/products/keto-coconut](https://kindkones.com/products/keto-coconut) — `en`, 2,119 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
14. [https://kindkones.com/products/keto-carrot-cake](https://kindkones.com/products/keto-carrot-cake) — `en`, 2,081 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1
15. [https://kindkones.com/products/wholemeal-waffle-cones](https://kindkones.com/products/wholemeal-waffle-cones) — `en`, 2,141 tokens, 3 env hits — keywords: `preservatives`×2, `energy`×1

## Env-word breakdown (matched, in original language)

- `preservatives` × 25
- `energy` × 19
- `natural` × 4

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
