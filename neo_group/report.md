# Word Count Report: https://www.neogroup.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,546
- **env_word_count:** 39
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://neogroup.com.sg/](https://neogroup.com.sg/)

## Sources cited (pages crawled)

1. [https://neogroup.com.sg/](https://neogroup.com.sg/) — `en`, 251 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
2. [https://neogroup.com.sg/about/awards-accolades](https://neogroup.com.sg/about/awards-accolades) — `en`, 422 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://neogroup.com.sg/about/competitive-strengths](https://neogroup.com.sg/about/competitive-strengths) — `en`, 565 tokens, 2 env hits — keywords: `wastage`×1, `sustainability`×1
4. [https://neogroup.com.sg/about/group-philosophy](https://neogroup.com.sg/about/group-philosophy) — `en`, 397 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://neogroup.com.sg/about/corporate-responsibility](https://neogroup.com.sg/about/corporate-responsibility) — `en`, 1,053 tokens, 10 env hits — keywords: `water`×5, `waste`×2, `sustainable`×2, `sustainability`×1
6. [https://neogroup.com.sg/about/sustainability](https://neogroup.com.sg/about/sustainability) — `en`, 234 tokens, 13 env hits — keywords: `sustainability`×5, `waste`×2, `emissions`×2, `environmental`×1, `water-saving`×1, `energy`×1, `solar`×1
7. [https://neogroup.com.sg/about/founder](https://neogroup.com.sg/about/founder) — `en`, 654 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://neogroup.com.sg/about/our-story](https://neogroup.com.sg/about/our-story) — `en`, 991 tokens, 2 env hits — keywords: `waste`×1, `sustainability`×1
9. [https://neogroup.com.sg/brands-and-services/property](https://neogroup.com.sg/brands-and-services/property) — `en`, 107 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://neogroup.com.sg/brands-and-services/home](https://neogroup.com.sg/brands-and-services/home) — `en`, 135 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://neogroup.com.sg/brands-and-services/retail](https://neogroup.com.sg/brands-and-services/retail) — `en`, 158 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://neogroup.com.sg/brands-and-services/catering](https://neogroup.com.sg/brands-and-services/catering) — `en`, 182 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://neogroup.com.sg/brands-and-services/manufacturing](https://neogroup.com.sg/brands-and-services/manufacturing) — `en`, 131 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://neogroup.com.sg/brands-and-services/supplies-and-trading](https://neogroup.com.sg/brands-and-services/supplies-and-trading) — `en`, 128 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://neogroup.com.sg/brands-and-services/beverages](https://neogroup.com.sg/brands-and-services/beverages) — `en`, 138 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 19
- `water` × 5
- `waste` × 5
- `sustainable` × 3
- `emissions` × 2
- `wastage` × 1
- `environmental` × 1
- `water-saving` × 1
- `energy` × 1
- `solar` × 1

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
