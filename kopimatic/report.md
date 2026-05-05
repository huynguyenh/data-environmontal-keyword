# Word Count Report: https://www.hawkermatic.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 4,803
- **env_word_count:** 18
- **env_orientation_raw:** 0.37%

## Sources cited (pages crawled)

1. [https://hawkermatic.com/](https://hawkermatic.com/) — `en`, 1,277 tokens, 4 env hits — keywords: `sustainable`×3, `water`×1
2. [https://hawkermatic.com/enterprisesg.gov.sg](https://hawkermatic.com/enterprisesg.gov.sg) — `?`, 0 tokens, 0 env hits
3. [https://hawkermatic.com/cert](https://hawkermatic.com/cert) — `en`, 104 tokens, 0 env hits
4. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722](https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722) — `en`, 396 tokens, 2 env hits — keywords: `water`×2
5. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b2-10-9-22](https://hawkermatic.com/cert/product/kopimatic-certification-course-b2-10-9-22) — `en`, 395 tokens, 2 env hits — keywords: `water`×2
6. [https://hawkermatic.com/cert/product-category/course](https://hawkermatic.com/cert/product-category/course) — `en`, 92 tokens, 0 env hits
7. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722?add-to-cart=40](https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722?add-to-cart=40) — `en`, 434 tokens, 2 env hits — keywords: `water`×2
8. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b3-8-10-22](https://hawkermatic.com/cert/product/kopimatic-certification-course-b3-8-10-22) — `en`, 396 tokens, 2 env hits — keywords: `water`×2
9. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722?add-to-cart=41](https://hawkermatic.com/cert/product/kopimatic-certification-course-b1-23722?add-to-cart=41) — `en`, 436 tokens, 2 env hits — keywords: `water`×2
10. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b2-10-9-22?add-to-cart=41](https://hawkermatic.com/cert/product/kopimatic-certification-course-b2-10-9-22?add-to-cart=41) — `en`, 435 tokens, 2 env hits — keywords: `water`×2
11. [https://hawkermatic.com/cert/product-category/course?add-to-cart=40](https://hawkermatic.com/cert/product-category/course?add-to-cart=40) — `en`, 130 tokens, 0 env hits
12. [https://hawkermatic.com/cert/product-category/course/page/2](https://hawkermatic.com/cert/product-category/course/page/2) — `en`, 71 tokens, 0 env hits
13. [https://hawkermatic.com/cert/product/kopimatic-certification-course-b3-8-10-22?add-to-cart=40](https://hawkermatic.com/cert/product/kopimatic-certification-course-b3-8-10-22?add-to-cart=40) — `en`, 434 tokens, 2 env hits — keywords: `water`×2
14. [https://hawkermatic.com/cert/product-category/course/page/2?add-to-cart=41](https://hawkermatic.com/cert/product-category/course/page/2?add-to-cart=41) — `en`, 111 tokens, 0 env hits
15. [https://hawkermatic.com/cert/product-category/course/page/1](https://hawkermatic.com/cert/product-category/course/page/1) — `en`, 92 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 15
- `sustainable` × 3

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
