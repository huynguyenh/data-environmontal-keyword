# Word Count Report: https://www.oak.group

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,602
- **env_word_count:** 83
- **env_orientation_raw:** 0.78%

## Multi-language alternates declared by site

- `en` → [https://oak.group/](https://oak.group/)

## Sources cited (pages crawled)

1. [https://oak.group/](https://oak.group/) — `en`, 673 tokens, 0 env hits
2. [https://oak.group/about-us](https://oak.group/about-us) — `en`, 1,325 tokens, 5 env hits — keywords: `environment`×3, `sustainable`×1, `carbon`×1
3. [https://oak.group/ESG](https://oak.group/ESG) — `en`, 726 tokens, 24 env hits — keywords: `carbon`×7, `sustainability`×5, `environmental`×3, `environment`×3, `emissions`×3, `sustainable`×2, `energy`×1
4. [https://oak.group/services/philanthropic-advisory-and-impact-giving](https://oak.group/services/philanthropic-advisory-and-impact-giving) — `en`, 790 tokens, 3 env hits — keywords: `sustainability`×3
5. [https://oak.group/services/bespoke-fund-solutions-and-special-projects](https://oak.group/services/bespoke-fund-solutions-and-special-projects) — `en`, 664 tokens, 4 env hits — keywords: `sustainability`×3, `energy`×1
6. [https://oak.group/services/listed-fund-advisory-and-administration](https://oak.group/services/listed-fund-advisory-and-administration) — `en`, 690 tokens, 4 env hits — keywords: `sustainability`×3, `energy`×1
7. [https://oak.group/services/private-trust-company-ptc-formation-and-administration](https://oak.group/services/private-trust-company-ptc-formation-and-administration) — `en`, 785 tokens, 3 env hits — keywords: `sustainability`×3
8. [https://oak.group/services/corporate-governance-and-secretarial-services](https://oak.group/services/corporate-governance-and-secretarial-services) — `en`, 685 tokens, 6 env hits — keywords: `sustainability`×3, `climate`×1, `emission`×1, `sustainable`×1
9. [https://oak.group/services/global-offshore-incorporations](https://oak.group/services/global-offshore-incorporations) — `en`, 678 tokens, 6 env hits — keywords: `sustainability`×3, `climate`×1, `emission`×1, `sustainable`×1
10. [https://oak.group/services/specialised-fund-accounting-and-financial-reporting](https://oak.group/services/specialised-fund-accounting-and-financial-reporting) — `en`, 782 tokens, 6 env hits — keywords: `sustainability`×3, `energy`×1, `emission`×1, `sustainable`×1
11. [https://oak.group/services/strategic-trust-structuring-and-stewardship](https://oak.group/services/strategic-trust-structuring-and-stewardship) — `en`, 794 tokens, 4 env hits — keywords: `sustainability`×3, `preserve`×1
12. [https://oak.group/services/corporate-services](https://oak.group/services/corporate-services) — `en`, 636 tokens, 6 env hits — keywords: `sustainability`×3, `climate`×1, `emission`×1, `sustainable`×1
13. [https://oak.group/services/escrow-and-independent-security-trustee-services](https://oak.group/services/escrow-and-independent-security-trustee-services) — `en`, 701 tokens, 6 env hits — keywords: `sustainability`×3, `climate`×1, `emission`×1, `sustainable`×1
14. [https://oak.group/services/corporate-domiciliation-and-leadership-solutions](https://oak.group/services/corporate-domiciliation-and-leadership-solutions) — `en`, 673 tokens, 6 env hits — keywords: `sustainability`×3, `climate`×1, `emission`×1, `sustainable`×1
15. [https://oak.group/services/global-tax-compliance-and-wealth-reporting](https://oak.group/services/global-tax-compliance-and-wealth-reporting) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 38
- `sustainable` × 9
- `carbon` × 8
- `environment` × 6
- `emission` × 6
- `climate` × 5
- `energy` × 4
- `environmental` × 3
- `emissions` × 3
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
