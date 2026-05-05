# Word Count Report: https://www.alphalab.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,827
- **env_word_count:** 19
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://alphalab.org/](https://alphalab.org/)

## Sources cited (pages crawled)

1. [https://alphalab.org/](https://alphalab.org/) — `en`, 981 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
2. [https://alphalab.org/about](https://alphalab.org/about) — `en`, 549 tokens, 0 env hits
3. [https://alphalab.org/tracks/gear](https://alphalab.org/tracks/gear) — `en`, 720 tokens, 0 env hits
4. [https://alphalab.org/tracks/software](https://alphalab.org/tracks/software) — `en`, 1,320 tokens, 2 env hits — keywords: `environment`×2
5. [https://alphalab.org/tracks/health](https://alphalab.org/tracks/health) — `en`, 1,318 tokens, 4 env hits — keywords: `environment`×3, `environments`×1
6. [https://alphalab.org/2025-cohort](https://alphalab.org/2025-cohort) — `en`, 505 tokens, 4 env hits — keywords: `waste`×2, `environments`×1, `energy`×1
7. [https://alphalab.org/accessibility-statement](https://alphalab.org/accessibility-statement) — `en`, 191 tokens, 0 env hits
8. [https://alphalab.org/tracks-robotics](https://alphalab.org/tracks-robotics) — `en`, 801 tokens, 0 env hits
9. [https://alphalab.org/tracks](https://alphalab.org/tracks) — `en`, 537 tokens, 0 env hits
10. [https://alphalab.org/apply](https://alphalab.org/apply) — `en`, 1,447 tokens, 0 env hits
11. [https://alphalab.org/2026-cohort](https://alphalab.org/2026-cohort) — `en`, 565 tokens, 6 env hits — keywords: `energy`×3, `solar`×3
12. [https://alphalab.org/news](https://alphalab.org/news) — `en`, 165 tokens, 0 env hits
13. [https://alphalab.org/news?paged=2](https://alphalab.org/news?paged=2) — `en`, 147 tokens, 0 env hits
14. [https://alphalab.org/news?paged=3](https://alphalab.org/news?paged=3) — `en`, 71 tokens, 1 env hits — keywords: `energy`×1
15. [https://alphalab.org/faq](https://alphalab.org/faq) — `en`, 1,510 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `energy` × 5
- `solar` × 3
- `environments` × 2
- `waste` × 2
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
