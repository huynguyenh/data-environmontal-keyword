# Word Count Report: https://www.rayn.group

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,511
- **env_word_count:** 43
- **env_orientation_raw:** 0.45%

## Multi-language alternates declared by site

- `en` → [https://rayn.group/](https://rayn.group/)

## Sources cited (pages crawled)

1. [https://rayn.group/](https://rayn.group/) — `en`, 120 tokens, 0 env hits
2. [https://rayn.group/about](https://rayn.group/about) — `en`, 177 tokens, 1 env hits — keywords: `environment`×1
3. [https://rayn.group/smart-buildings-for-a-sustainable-tomorrow](https://rayn.group/smart-buildings-for-a-sustainable-tomorrow) — `en`, 407 tokens, 17 env hits — keywords: `energy`×9, `sustainable`×2, `climate`×1, `natural`×1, `carbon`×1, `environment`×1, `sustainability`×1, `environmental`×1
4. [https://rayn.group/the-profound-impact-of-empathy](https://rayn.group/the-profound-impact-of-empathy) — `en`, 1,069 tokens, 0 env hits
5. [https://rayn.group/our-work](https://rayn.group/our-work) — `en`, 564 tokens, 21 env hits — keywords: `energy`×7, `sustainability`×5, `sustainable`×3, `climate`×2, `environmental`×2, `emissions`×2
6. [https://rayn.group/blogs](https://rayn.group/blogs) — `en`, 199 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://rayn.group/rayninsights](https://rayn.group/rayninsights) — `en`, 60 tokens, 0 env hits
8. [https://rayn.group/leadership](https://rayn.group/leadership) — `en`, 344 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://rayn.group/implementing-product-analytics](https://rayn.group/implementing-product-analytics) — `en`, 1,278 tokens, 0 env hits
10. [https://rayn.group/introduction-to-product-analytics](https://rayn.group/introduction-to-product-analytics) — `en`, 561 tokens, 0 env hits
11. [https://rayn.group/aws-cloud-search-service](https://rayn.group/aws-cloud-search-service) — `en`, 843 tokens, 0 env hits
12. [https://rayn.group/towellers-modernizing-a-traditional-textile-company](https://rayn.group/towellers-modernizing-a-traditional-textile-company) — `en`, 667 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://rayn.group/product-analytics-reports-insights](https://rayn.group/product-analytics-reports-insights) — `en`, 1,095 tokens, 0 env hits
14. [https://rayn.group/right-platform-for-your-website](https://rayn.group/right-platform-for-your-website) — `en`, 1,214 tokens, 0 env hits
15. [https://rayn.group/first-30-days-as-product-manager](https://rayn.group/first-30-days-as-product-manager) — `en`, 913 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 16
- `sustainability` × 8
- `sustainable` × 6
- `environment` × 3
- `climate` × 3
- `environmental` × 3
- `emissions` × 2
- `natural` × 1
- `carbon` × 1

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
