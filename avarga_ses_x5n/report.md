# Word Count Report: https://www.avarga.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,469
- **env_word_count:** 45
- **env_orientation_raw:** 0.82%

## Multi-language alternates declared by site

- `en` → [https://avarga.com.sg/](https://avarga.com.sg/)

## Sources cited (pages crawled)

1. [https://avarga.com.sg/](https://avarga.com.sg/) — `en`, 169 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
2. [https://avarga.com.sg/about-us/corporate-social-responsibility](https://avarga.com.sg/about-us/corporate-social-responsibility) — `en`, 1,156 tokens, 3 env hits — keywords: `sustainable`×1, `water`×1, `natural`×1
3. [https://avarga.com.sg/about-us/key-management-personnel](https://avarga.com.sg/about-us/key-management-personnel) — `en`, 441 tokens, 0 env hits
4. [https://avarga.com.sg/about-us/corporate-profile](https://avarga.com.sg/about-us/corporate-profile) — `en`, 298 tokens, 2 env hits — keywords: `sustainable`×2
5. [https://avarga.com.sg/about-us/corporate-information](https://avarga.com.sg/about-us/corporate-information) — `en`, 275 tokens, 0 env hits
6. [https://avarga.com.sg/about-us/group-structure](https://avarga.com.sg/about-us/group-structure) — `mixed`, 167 tokens, 0 env hits
7. [https://avarga.com.sg/investor-relations/sustainability-reports](https://avarga.com.sg/investor-relations/sustainability-reports) — `en`, 295 tokens, 17 env hits — keywords: `sustainability`×14, `environmentally`×1, `sustainable`×1, `environment`×1
8. [https://avarga.com.sg/about-us/board-of-directors](https://avarga.com.sg/about-us/board-of-directors) — `en`, 1,025 tokens, 0 env hits
9. [https://avarga.com.sg/about-us/corporate-governance](https://avarga.com.sg/about-us/corporate-governance) — `en`, 675 tokens, 2 env hits — keywords: `environment`×1, `wasting`×1
10. [https://avarga.com.sg/sustainability_repor/sustainability-report-2025-extracted-from-annual-report-2025](https://avarga.com.sg/sustainability_repor/sustainability-report-2025-extracted-from-annual-report-2025) — `mixed`, 163 tokens, 3 env hits — keywords: `sustainability`×3
11. [https://avarga.com.sg/sustainability_repor/sustainability-report-2024-extracted-from-annual-report-2024](https://avarga.com.sg/sustainability_repor/sustainability-report-2024-extracted-from-annual-report-2024) — `mixed`, 163 tokens, 3 env hits — keywords: `sustainability`×3
12. [https://avarga.com.sg/sustainability_repor/sustainability-report-2023-extracted-from-annual-report-2023](https://avarga.com.sg/sustainability_repor/sustainability-report-2023-extracted-from-annual-report-2023) — `mixed`, 163 tokens, 3 env hits — keywords: `sustainability`×3
13. [https://avarga.com.sg/sustainability_repor/sustainability-report-2022-extracted-from-annual-report-2022](https://avarga.com.sg/sustainability_repor/sustainability-report-2022-extracted-from-annual-report-2022) — `mixed`, 163 tokens, 3 env hits — keywords: `sustainability`×3
14. [https://avarga.com.sg/sustainability_repor/sustainability-report-2021](https://avarga.com.sg/sustainability_repor/sustainability-report-2021) — `mixed`, 158 tokens, 3 env hits — keywords: `sustainability`×3
15. [https://avarga.com.sg/sustainability_repor/sustainability-report-2020](https://avarga.com.sg/sustainability_repor/sustainability-report-2020) — `mixed`, 158 tokens, 3 env hits — keywords: `sustainability`×3

## Env-word breakdown (matched, in original language)

- `sustainability` × 32
- `sustainable` × 6
- `environment` × 2
- `environmental` × 1
- `water` × 1
- `natural` × 1
- `environmentally` × 1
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
