# Word Count Report: https://www.zedra.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,857
- **env_word_count:** 21
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://zedra.com/](https://zedra.com/)

## Sources cited (pages crawled)

1. [https://zedra.com/](https://zedra.com/) — `en`, 564 tokens, 0 env hits
2. [https://zedra.com/about/the-zedra-story](https://zedra.com/about/the-zedra-story) — `en`, 1,602 tokens, 0 env hits
3. [https://zedra.com/about/vision-mission-values](https://zedra.com/about/vision-mission-values) — `en`, 514 tokens, 0 env hits
4. [https://zedra.com/about/leadership-team](https://zedra.com/about/leadership-team) — `en`, 235 tokens, 1 env hits — keywords: `environment`×1
5. [https://zedra.com/corporate-services/esg-administration](https://zedra.com/corporate-services/esg-administration) — `en`, 562 tokens, 5 env hits — keywords: `sustainable`×2, `sustainability`×2, `eco-friendly`×1
6. [https://zedra.com/about/anti-bribery-corruption](https://zedra.com/about/anti-bribery-corruption) — `en`, 333 tokens, 0 env hits
7. [https://zedra.com/about/modern-slavery](https://zedra.com/about/modern-slavery) — `en`, 470 tokens, 0 env hits
8. [https://zedra.com/services/private-client-services](https://zedra.com/services/private-client-services) — `en`, 833 tokens, 3 env hits — keywords: `preserving`×2, `eco-friendly`×1
9. [https://zedra.com/fund-services/pre-launch-consulting-onboarding](https://zedra.com/fund-services/pre-launch-consulting-onboarding) — `en`, 2,568 tokens, 2 env hits — keywords: `environment`×1, `eco-friendly`×1
10. [https://zedra.com/private-client-services/marine-aviation/accounting-vat-reporting](https://zedra.com/private-client-services/marine-aviation/accounting-vat-reporting) — `en`, 202 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://zedra.com/corporate-services/entity-management/audit-assurance-advisory](https://zedra.com/corporate-services/entity-management/audit-assurance-advisory) — `en`, 634 tokens, 1 env hits — keywords: `environment`×1
12. [https://zedra.com/private-client-services/marine-aviation/eu-importation](https://zedra.com/private-client-services/marine-aviation/eu-importation) — `en`, 233 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://zedra.com/fund-services/fund-compliance-regulatory-monitoring](https://zedra.com/fund-services/fund-compliance-regulatory-monitoring) — `en`, 2,850 tokens, 4 env hits — keywords: `environment`×1, `environments`×1, `sustainability`×1, `eco-friendly`×1
14. [https://zedra.com/private-client-services/private-wealth-protection/trust-foundation-services](https://zedra.com/private-client-services/private-wealth-protection/trust-foundation-services) — `en`, 497 tokens, 1 env hits — keywords: `preserve`×1
15. [https://zedra.com/services/corporate-services](https://zedra.com/services/corporate-services) — `en`, 760 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `sustainability` × 5
- `eco-friendly` × 4
- `sustainable` × 3
- `preserving` × 2
- `environments` × 1
- `preserve` × 1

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
