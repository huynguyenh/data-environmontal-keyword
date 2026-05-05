# Word Count Report: https://mimin.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,804
- **env_word_count:** 4
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://mimin.io/](https://mimin.io/)

## Sources cited (pages crawled)

1. [https://mimin.io/](https://mimin.io/) — `en`, 839 tokens, 2 env hits — keywords: `preserve`×1, `preserved`×1
2. [https://mimin.io/solutions/food-and-beverage](https://mimin.io/solutions/food-and-beverage) — `en`, 824 tokens, 0 env hits
3. [https://mimin.io/solutions/financial-services](https://mimin.io/solutions/financial-services) — `en`, 892 tokens, 0 env hits
4. [https://mimin.io/solutions/education](https://mimin.io/solutions/education) — `en`, 920 tokens, 0 env hits
5. [https://mimin.io/solutions/logistic-and-transportation](https://mimin.io/solutions/logistic-and-transportation) — `en`, 866 tokens, 0 env hits
6. [https://mimin.io/services/implementation](https://mimin.io/services/implementation) — `en`, 589 tokens, 0 env hits
7. [https://mimin.io/services/waba-platform](https://mimin.io/services/waba-platform) — `en`, 664 tokens, 0 env hits
8. [https://mimin.io/solutions/hospitality](https://mimin.io/solutions/hospitality) — `en`, 826 tokens, 0 env hits
9. [https://mimin.io/services/integration-service](https://mimin.io/services/integration-service) — `en`, 623 tokens, 1 env hits — keywords: `environment`×1
10. [https://mimin.io/products/mass-messaging](https://mimin.io/products/mass-messaging) — `en`, 800 tokens, 0 env hits
11. [https://mimin.io/products](https://mimin.io/products) — `en`, 622 tokens, 0 env hits
12. [https://mimin.io/solutions/health-and-pharmacy](https://mimin.io/solutions/health-and-pharmacy) — `en`, 951 tokens, 1 env hits — keywords: `natural`×1
13. [https://mimin.io/products/unified-dashboard](https://mimin.io/products/unified-dashboard) — `en`, 732 tokens, 0 env hits
14. [https://mimin.io/solutions/property-developer-and-real-estate](https://mimin.io/solutions/property-developer-and-real-estate) — `en`, 1,054 tokens, 0 env hits
15. [https://mimin.io/services/solution-design-and-configuration](https://mimin.io/services/solution-design-and-configuration) — `en`, 602 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 1
- `preserved` × 1
- `environment` × 1
- `natural` × 1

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
