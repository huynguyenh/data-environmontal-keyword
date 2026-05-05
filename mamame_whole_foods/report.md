# Word Count Report: https://www.mamamewholefoods.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,325
- **env_word_count:** 7
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://mamamewholefoods.com/](https://mamamewholefoods.com/)

## Sources cited (pages crawled)

1. [https://mamamewholefoods.com/](https://mamamewholefoods.com/) — `en`, 368 tokens, 0 env hits
2. [https://mamamewholefoods.com/products/tempeh-chips-box-of-12](https://mamamewholefoods.com/products/tempeh-chips-box-of-12) — `en`, 70 tokens, 0 env hits
3. [https://mamamewholefoods.com/products/tempeh-chips-50g-bundle-of-6](https://mamamewholefoods.com/products/tempeh-chips-50g-bundle-of-6) — `en`, 56 tokens, 0 env hits
4. [https://mamamewholefoods.com/products/tempeh-chips-box-of-6](https://mamamewholefoods.com/products/tempeh-chips-box-of-6) — `en`, 68 tokens, 0 env hits
5. [https://mamamewholefoods.com/products/tempeh-chips-50g-sampler-bundle-of-6](https://mamamewholefoods.com/products/tempeh-chips-50g-sampler-bundle-of-6) — `en`, 56 tokens, 0 env hits
6. [https://mamamewholefoods.com/products/tempeh-chips](https://mamamewholefoods.com/products/tempeh-chips) — `en`, 63 tokens, 0 env hits
7. [https://mamamewholefoods.com/products/tempeh-chips-bundle-of-3](https://mamamewholefoods.com/products/tempeh-chips-bundle-of-3) — `en`, 70 tokens, 0 env hits
8. [https://mamamewholefoods.com/pages/ingredients](https://mamamewholefoods.com/pages/ingredients) — `en`, 566 tokens, 5 env hits — keywords: `environmental`×2, `energy`×2, `natural`×1
9. [https://mamamewholefoods.com/pages/ways-to-enjoy](https://mamamewholefoods.com/pages/ways-to-enjoy) — `en`, 167 tokens, 0 env hits
10. [https://mamamewholefoods.com/collections/all](https://mamamewholefoods.com/collections/all) — `en`, 90 tokens, 0 env hits
11. [https://mamamewholefoods.com/pages/press](https://mamamewholefoods.com/pages/press) — `en`, 141 tokens, 0 env hits
12. [https://mamamewholefoods.com/pages/our-story](https://mamamewholefoods.com/pages/our-story) — `en`, 305 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
13. [https://mamamewholefoods.com/pages/find-us](https://mamamewholefoods.com/pages/find-us) — `en`, 267 tokens, 0 env hits
14. [https://mamamewholefoods.com/search](https://mamamewholefoods.com/search) — `en`, 38 tokens, 0 env hits
15. [https://mamamewholefoods.com/sitemap_products_1.xml?from=9382543917336&amp;to=9750892544280](https://mamamewholefoods.com/sitemap_products_1.xml?from=9382543917336&amp;to=9750892544280) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 2
- `energy` × 2
- `natural` × 1
- `environment` × 1
- `sustainable` × 1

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
