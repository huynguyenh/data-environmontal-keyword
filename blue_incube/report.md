# Word Count Report: https://www.blueincube.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,887
- **env_word_count:** 37
- **env_orientation_raw:** 0.95%

## Multi-language alternates declared by site

- `en` → [https://blueincube.com/](https://blueincube.com/)

## Sources cited (pages crawled)

1. [https://blueincube.com/](https://blueincube.com/) — `en`, 272 tokens, 5 env hits — keywords: `sustainable`×3, `carbon`×1, `air`×1
2. [https://blueincube.com/about-us](https://blueincube.com/about-us) — `en`, 765 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://blueincube.com/event-details/building-scalable-b2b-cloud-solutions-from-sustainability-to-manufacturing](https://blueincube.com/event-details/building-scalable-b2b-cloud-solutions-from-sustainability-to-manufacturing) — `en`, 288 tokens, 9 env hits — keywords: `sustainability`×4, `carbon`×4, `sustainable`×1
4. [https://blueincube.com/venturebuilding](https://blueincube.com/venturebuilding) — `en`, 694 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
5. [https://blueincube.com/partnerwithus](https://blueincube.com/partnerwithus) — `en`, 343 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://blueincube.com/portfolio2](https://blueincube.com/portfolio2) — `en`, 192 tokens, 5 env hits — keywords: `carbon`×2, `emissions`×1, `air`×1, `natural`×1
7. [https://blueincube.com/portfolio](https://blueincube.com/portfolio) — `en`, 192 tokens, 5 env hits — keywords: `carbon`×2, `emissions`×1, `air`×1, `natural`×1
8. [https://blueincube.com/event-details/from-zero-to-one-building-products-that-shape-the-future](https://blueincube.com/event-details/from-zero-to-one-building-products-that-shape-the-future) — `en`, 219 tokens, 0 env hits
9. [https://blueincube.com/event-details/funding-the-future-deep-tech-venture-building-sg-funding](https://blueincube.com/event-details/funding-the-future-deep-tech-venture-building-sg-funding) — `en`, 253 tokens, 0 env hits
10. [https://blueincube.com/event-details/optimizing-cloud-deployment-for-startup-success](https://blueincube.com/event-details/optimizing-cloud-deployment-for-startup-success) — `en`, 221 tokens, 1 env hits — keywords: `environment`×1
11. [https://blueincube.com/news-1](https://blueincube.com/news-1) — `en`, 136 tokens, 2 env hits — keywords: `carbon`×1, `natural`×1
12. [https://blueincube.com/news-1/tags/amazonwebservices](https://blueincube.com/news-1/tags/amazonwebservices) — `en`, 53 tokens, 0 env hits
13. [https://blueincube.com/news-1/categories/news](https://blueincube.com/news-1/categories/news) — `en`, 166 tokens, 5 env hits — keywords: `carbon`×2, `natural`×2, `climate`×1
14. [https://blueincube.com/news-1/categories/resources](https://blueincube.com/news-1/categories/resources) — `en`, 31 tokens, 0 env hits
15. [https://blueincube.com/news-1/categories/media](https://blueincube.com/news-1/categories/media) — `en`, 62 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 12
- `sustainability` × 8
- `sustainable` × 5
- `natural` × 5
- `air` × 3
- `emissions` × 2
- `environment` × 1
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
