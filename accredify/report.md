# Word Count Report: https://www.accredify.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,750
- **env_word_count:** 153
- **env_orientation_raw:** 0.86%

## Multi-language alternates declared by site

- `en` → [https://accredify.io/](https://accredify.io/)

## Sources cited (pages crawled)

1. [https://accredify.io/](https://accredify.io/) — `en`, 1,172 tokens, 0 env hits
2. [https://accredify.io/about-accredify](https://accredify.io/about-accredify) — `en`, 696 tokens, 1 env hits — keywords: `environment`×1
3. [https://accredify.io/press-release/press-release-thalassa-consulting-and-accredify-assisting-nsw-department-of-planning-and-environment](https://accredify.io/press-release/press-release-thalassa-consulting-and-accredify-assisting-nsw-department-of-planning-and-environment) — `en`, 2,948 tokens, 134 env hits — keywords: `water`×119, `environment`×15
4. [https://accredify.io/other-industries](https://accredify.io/other-industries) — `en`, 726 tokens, 0 env hits
5. [https://accredify.io/accredify-aws](https://accredify.io/accredify-aws) — `en`, 651 tokens, 0 env hits
6. [https://accredify.io/verify](https://accredify.io/verify) — `en`, 47 tokens, 0 env hits
7. [https://accredify.io/document-generation](https://accredify.io/document-generation) — `en`, 1,210 tokens, 4 env hits — keywords: `preserve`×1, `preserves`×1, `sustainability`×1, `waste`×1
8. [https://accredify.io/education](https://accredify.io/education) — `en`, 1,357 tokens, 0 env hits
9. [https://accredify.io/partner-programme](https://accredify.io/partner-programme) — `en`, 2,060 tokens, 0 env hits
10. [https://accredify.io/multi-standard-flexibility](https://accredify.io/multi-standard-flexibility) — `en`, 774 tokens, 4 env hits — keywords: `environments`×2, `wastage`×1, `air`×1
11. [https://accredify.io/public-sector](https://accredify.io/public-sector) — `en`, 1,912 tokens, 1 env hits — keywords: `environments`×1
12. [https://accredify.io/security](https://accredify.io/security) — `en`, 1,319 tokens, 8 env hits — keywords: `environments`×4, `environment`×4
13. [https://accredify.io/analytics](https://accredify.io/analytics) — `en`, 703 tokens, 0 env hits
14. [https://accredify.io/verifiable-documents](https://accredify.io/verifiable-documents) — `en`, 374 tokens, 0 env hits
15. [https://accredify.io/pilot-programme](https://accredify.io/pilot-programme) — `en`, 1,801 tokens, 1 env hits — keywords: `wasting`×1

## Env-word breakdown (matched, in original language)

- `water` × 119
- `environment` × 20
- `environments` × 7
- `preserve` × 1
- `preserves` × 1
- `sustainability` × 1
- `waste` × 1
- `wastage` × 1
- `air` × 1
- `wasting` × 1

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
