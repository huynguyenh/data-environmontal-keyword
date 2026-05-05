# Word Count Report: https://www.revivobio.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,124
- **env_word_count:** 22
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://revivobio.com/](https://revivobio.com/)

## Sources cited (pages crawled)

1. [https://revivobio.com/](https://revivobio.com/) — `en`, 429 tokens, 0 env hits
2. [https://revivobio.com/about-us](https://revivobio.com/about-us) — `en`, 532 tokens, 2 env hits — keywords: `natural`×1, `toxicologists`×1
3. [https://revivobio.com/post/navigating-changes-revivo-biosystems-at-the-forefront-of-ethical-innovation-at-pchi-shanghai-china](https://revivobio.com/post/navigating-changes-revivo-biosystems-at-the-forefront-of-ethical-innovation-at-pchi-shanghai-china) — `en`, 424 tokens, 2 env hits — keywords: `sustainability`×2
4. [https://revivobio.com/post/how-to-elevate-your-product-claims-for-maximum-impact](https://revivobio.com/post/how-to-elevate-your-product-claims-for-maximum-impact) — `en`, 371 tokens, 3 env hits — keywords: `natural`×2, `environment`×1
5. [https://revivobio.com/post/reach-your-market-faster-more-cost-efficiently-more-ethically](https://revivobio.com/post/reach-your-market-faster-more-cost-efficiently-more-ethically) — `en`, 156 tokens, 0 env hits
6. [https://revivobio.com/post/mapping-our-impactful-product-journey](https://revivobio.com/post/mapping-our-impactful-product-journey) — `en`, 420 tokens, 1 env hits — keywords: `natural`×1
7. [https://revivobio.com/post/curious-about-our-products-and-testing-services-discover-the-top-3-burning-questions](https://revivobio.com/post/curious-about-our-products-and-testing-services-discover-the-top-3-burning-questions) — `en`, 612 tokens, 1 env hits — keywords: `natural`×1
8. [https://revivobio.com/other-services](https://revivobio.com/other-services) — `en`, 177 tokens, 1 env hits — keywords: `toxicity`×1
9. [https://revivobio.com/services](https://revivobio.com/services) — `en`, 1,295 tokens, 4 env hits — keywords: `environment`×1, `air`×1, `toxicity`×1, `natural`×1
10. [https://revivobio.com/products](https://revivobio.com/products) — `en`, 266 tokens, 0 env hits
11. [https://revivobio.com/distributors](https://revivobio.com/distributors) — `en`, 232 tokens, 1 env hits — keywords: `natural`×1
12. [https://revivobio.com/specialoffers](https://revivobio.com/specialoffers) — `en`, 371 tokens, 5 env hits — keywords: `waste`×1, `environments`×1, `natural`×1, `environment`×1, `preserving`×1
13. [https://revivobio.com/post/revivo-biosystems-chronological-aging-model-wins-outstanding-innovation-award](https://revivobio.com/post/revivo-biosystems-chronological-aging-model-wins-outstanding-innovation-award) — `en`, 398 tokens, 2 env hits — keywords: `natural`×2
14. [https://revivobio.com/expertise](https://revivobio.com/expertise) — `en`, 320 tokens, 0 env hits
15. [https://revivobio.com/blog](https://revivobio.com/blog) — `en`, 121 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 10
- `environment` × 3
- `sustainability` × 2
- `toxicity` × 2
- `toxicologists` × 1
- `air` × 1
- `waste` × 1
- `environments` × 1
- `preserving` × 1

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
