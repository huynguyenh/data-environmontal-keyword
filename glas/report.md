# Word Count Report: https://www.glas.agency

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,319
- **env_word_count:** 19
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://glas.agency/](https://glas.agency/)

## Sources cited (pages crawled)

1. [https://glas.agency/](https://glas.agency/) — `en`, 2,031 tokens, 0 env hits
2. [https://glas.agency/about-us](https://glas.agency/about-us) — `en`, 972 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://glas.agency/services/direct-lending](https://glas.agency/services/direct-lending) — `en`, 1,410 tokens, 0 env hits
4. [https://glas.agency/services/escrow-services](https://glas.agency/services/escrow-services) — `en`, 1,377 tokens, 0 env hits
5. [https://glas.agency/services/structured-finance](https://glas.agency/services/structured-finance) — `en`, 1,331 tokens, 0 env hits
6. [https://glas.agency/services/high-yield](https://glas.agency/services/high-yield) — `en`, 1,283 tokens, 0 env hits
7. [https://glas.agency/services/loan-closing](https://glas.agency/services/loan-closing) — `en`, 1,331 tokens, 0 env hits
8. [https://glas.agency/services/trustee-services](https://glas.agency/services/trustee-services) — `en`, 1,446 tokens, 0 env hits
9. [https://glas.agency/services/restructuring-and-insolvency](https://glas.agency/services/restructuring-and-insolvency) — `en`, 1,496 tokens, 0 env hits
10. [https://glas.agency/services/loan-administration](https://glas.agency/services/loan-administration) — `en`, 1,390 tokens, 0 env hits
11. [https://glas.agency/services/liability-management-services](https://glas.agency/services/liability-management-services) — `en`, 1,238 tokens, 0 env hits
12. [https://glas.agency/services/syndicated-lending](https://glas.agency/services/syndicated-lending) — `en`, 1,336 tokens, 0 env hits
13. [https://glas.agency/services/project-finance](https://glas.agency/services/project-finance) — `en`, 1,348 tokens, 1 env hits — keywords: `energy`×1
14. [https://glas.agency/2026/03/23/glas-supports-e167m-project-financing-for-nexwell-power](https://glas.agency/2026/03/23/glas-supports-e167m-project-financing-for-nexwell-power) — `en`, 680 tokens, 8 env hits — keywords: `energy`×5, `solar`×3
15. [https://glas.agency/2026/03/25/glas-germany-is-proud-to-support-billion-euro-financing-package-secured-by-enerparc-ag](https://glas.agency/2026/03/25/glas-germany-is-proud-to-support-billion-euro-financing-package-secured-by-enerparc-ag) — `en`, 650 tokens, 9 env hits — keywords: `solar`×5, `energy`×4

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `solar` × 8
- `sustainable` × 1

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
