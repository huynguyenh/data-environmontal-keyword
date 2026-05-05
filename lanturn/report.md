# Word Count Report: https://www.lanturn.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,913
- **env_word_count:** 9
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://lanturn.com/](https://lanturn.com/)

## Sources cited (pages crawled)

1. [https://lanturn.com/](https://lanturn.com/) — `en`, 987 tokens, 0 env hits
2. [https://lanturn.com/sg/about-us/advisers](https://lanturn.com/sg/about-us/advisers) — `en`, 405 tokens, 1 env hits — keywords: `energy`×1
3. [https://lanturn.com/sg/about-us](https://lanturn.com/sg/about-us) — `en`, 1,200 tokens, 1 env hits — keywords: `air`×1
4. [https://lanturn.com/hk/about-us](https://lanturn.com/hk/about-us) — `en`, 865 tokens, 1 env hits — keywords: `air`×1
5. [https://lanturn.com/hk/about-us/advisers](https://lanturn.com/hk/about-us/advisers) — `en`, 660 tokens, 1 env hits — keywords: `energy`×1
6. [https://lanturn.com/sg/corporate-services/entity-management/lanturn-entity-management-platform-faq/what-are-the-user-roles-permissions](https://lanturn.com/sg/corporate-services/entity-management/lanturn-entity-management-platform-faq/what-are-the-user-roles-permissions) — `en`, 324 tokens, 0 env hits
7. [https://lanturn.com/sg/corporate-services/knowledge-hub-service-related-faqs/accounting-and-financial-services-faqs/what-about-dividend-taxation-between-singapore-companies](https://lanturn.com/sg/corporate-services/knowledge-hub-service-related-faqs/accounting-and-financial-services-faqs/what-about-dividend-taxation-between-singapore-companies) — `en`, 76 tokens, 0 env hits
8. [https://lanturn.com/sg/corporate-services/knowledge-hub-service-related-faqs/payroll-services/can-payroll-service-providers-handle-statutory-submissions](https://lanturn.com/sg/corporate-services/knowledge-hub-service-related-faqs/payroll-services/can-payroll-service-providers-handle-statutory-submissions) — `en`, 84 tokens, 0 env hits
9. [https://lanturn.com/lanturn-knowledge-hub/about-lanturn-entity-management](https://lanturn.com/lanturn-knowledge-hub/about-lanturn-entity-management) — `en`, 17 tokens, 0 env hits
10. [https://lanturn.com/lanturn-knowledge-hub/about-lanturn-fund-services-platform](https://lanturn.com/lanturn-knowledge-hub/about-lanturn-fund-services-platform) — `en`, 20 tokens, 0 env hits
11. [https://lanturn.com/sg/corporate-services/accounting](https://lanturn.com/sg/corporate-services/accounting) — `en`, 1,428 tokens, 0 env hits
12. [https://lanturn.com/sg/fund-services/investment-and-fund-management-services](https://lanturn.com/sg/fund-services/investment-and-fund-management-services) — `en`, 763 tokens, 1 env hits — keywords: `waterfall`×1
13. [https://lanturn.com/sg/corporate-services/accounting-2](https://lanturn.com/sg/corporate-services/accounting-2) — `en`, 1,428 tokens, 0 env hits
14. [https://lanturn.com/sg/corporate-services/entity-management](https://lanturn.com/sg/corporate-services/entity-management) — `en`, 1,440 tokens, 3 env hits — keywords: `environment`×2, `waste`×1
15. [https://lanturn.com/sg/fund-services/fund-administration](https://lanturn.com/sg/fund-services/fund-administration) — `en`, 1,216 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `energy` × 2
- `air` × 2
- `waterfall` × 1
- `waste` × 1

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
