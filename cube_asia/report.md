# Word Count Report: https://www.cube.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,421
- **env_word_count:** 9
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://cube.asia/](https://cube.asia/)

## Sources cited (pages crawled)

1. [https://cube.asia/](https://cube.asia/) — `en`, 476 tokens, 0 env hits
2. [https://cube.asia/about-us](https://cube.asia/about-us) — `en`, 464 tokens, 1 env hits — keywords: `environment`×1
3. [https://cube.asia/e-commerce-glossary/commission-fee](https://cube.asia/e-commerce-glossary/commission-fee) — `en`, 96 tokens, 0 env hits
4. [https://cube.asia/e-commerce-glossary/commission-rate](https://cube.asia/e-commerce-glossary/commission-rate) — `en`, 97 tokens, 0 env hits
5. [https://cube.asia/read/what-you-need-to-know-about-shopee-commission-rate-and-fee](https://cube.asia/read/what-you-need-to-know-about-shopee-commission-rate-and-fee) — `en`, 892 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://cube.asia/read/singapore-ecommerce-insights-platforms-trends-influencer-impact](https://cube.asia/read/singapore-ecommerce-insights-platforms-trends-influencer-impact) — `en`, 2,392 tokens, 1 env hits — keywords: `air`×1
7. [https://cube.asia/read/how-fake-reviews-impact-consumer-trust-ecommerce](https://cube.asia/read/how-fake-reviews-impact-consumer-trust-ecommerce) — `en`, 1,142 tokens, 1 env hits — keywords: `eroding`×1
8. [https://cube.asia/read/alibaba-impact-on-smes-southeast-asia](https://cube.asia/read/alibaba-impact-on-smes-southeast-asia) — `en`, 951 tokens, 0 env hits
9. [https://cube.asia/product-tagging](https://cube.asia/product-tagging) — `en`, 396 tokens, 0 env hits
10. [https://cube.asia/why-cube](https://cube.asia/why-cube) — `en`, 270 tokens, 0 env hits
11. [https://cube.asia/data-security](https://cube.asia/data-security) — `en`, 292 tokens, 1 env hits — keywords: `environment`×1
12. [https://cube.asia/cube-pulse](https://cube.asia/cube-pulse) — `en`, 233 tokens, 1 env hits — keywords: `energy`×1
13. [https://cube.asia/report_pages/the-rise-of-authenticity-driven-sea-e-commerce](https://cube.asia/report_pages/the-rise-of-authenticity-driven-sea-e-commerce) — `en`, 516 tokens, 2 env hits — keywords: `environments`×2
14. [https://cube.asia/e-commerce-glossary](https://cube.asia/e-commerce-glossary) — `en`, 396 tokens, 0 env hits
15. [https://cube.asia/shopee-take-rate-tracker](https://cube.asia/shopee-take-rate-tracker) — `en`, 1,808 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `environments` × 2
- `sustainable` × 1
- `air` × 1
- `eroding` × 1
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
