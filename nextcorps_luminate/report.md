# Word Count Report: https://www.luminate.org

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,480
- **env_word_count:** 37
- **env_orientation_raw:** 0.35%

## Multi-language alternates declared by site

- `en` → [https://luminate.org/](https://luminate.org/)

## Sources cited (pages crawled)

1. [https://luminate.org/](https://luminate.org/) — `en`, 375 tokens, 0 env hits
2. [https://luminate.org/about](https://luminate.org/about) — `en`, 1,630 tokens, 0 env hits
3. [https://luminate.org/mesodyne-discovers-a-new-way-to-deliver-power-in-challenging-environments](https://luminate.org/mesodyne-discovers-a-new-way-to-deliver-power-in-challenging-environments) — `en`, 501 tokens, 5 env hits — keywords: `environments`×3, `air`×1, `solar`×1
4. [https://luminate.org/arovia-makes-an-impact-with-collapsible-screens](https://luminate.org/arovia-makes-an-impact-with-collapsible-screens) — `en`, 944 tokens, 0 env hits
5. [https://luminate.org/exprimarys-health-care-technology-aims-to-impact-every-human](https://luminate.org/exprimarys-health-care-technology-aims-to-impact-every-human) — `en`, 428 tokens, 0 env hits
6. [https://luminate.org/lightening-the-load-how-photonics-is-reducing-our-environmental-impact](https://luminate.org/lightening-the-load-how-photonics-is-reducing-our-environmental-impact) — `en`, 222 tokens, 7 env hits — keywords: `environmental`×2, `sustainability`×1, `energy`×1, `environment`×1, `solar`×1, `eco-friendly`×1
7. [https://luminate.org/sanoor-laser-lifi-offers-connectivity-solutions-for-challenging-environments](https://luminate.org/sanoor-laser-lifi-offers-connectivity-solutions-for-challenging-environments) — `en`, 277 tokens, 5 env hits — keywords: `environments`×3, `eco-friendly`×1, `environmental`×1
8. [https://luminate.org/growing-momentum-greater-impact](https://luminate.org/growing-momentum-greater-impact) — `en`, 910 tokens, 4 env hits — keywords: `energy`×1, `air`×1, `environments`×1, `sustainable`×1
9. [https://luminate.org/startup-brings-robust-eye-tracking-technology-to-mission-critical-environments-and-consumer-applications](https://luminate.org/startup-brings-robust-eye-tracking-technology-to-mission-critical-environments-and-consumer-applications) — `en`, 679 tokens, 7 env hits — keywords: `environments`×5, `environment`×2
10. [https://luminate.org/spotlight-on-nordetect-biochemical-analysis-tools-for-sustainable-precision-agriculture](https://luminate.org/spotlight-on-nordetect-biochemical-analysis-tools-for-sustainable-precision-agriculture) — `en`, 213 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
11. [https://luminate.org/about-semiconductor](https://luminate.org/about-semiconductor) — `en`, 1,494 tokens, 0 env hits
12. [https://luminate.org/apply?utm_source=luminate&utm_medium=semiconductor_aboutpg&utm_campaign=cohort8](https://luminate.org/apply?utm_source=luminate&utm_medium=semiconductor_aboutpg&utm_campaign=cohort8) — `en`, 340 tokens, 0 env hits
13. [https://luminate.org/news](https://luminate.org/news) — `en`, 1,979 tokens, 3 env hits — keywords: `air`×1, `climate`×1, `energy-efficient`×1
14. [https://luminate.org/circle-optics](https://luminate.org/circle-optics) — `en`, 164 tokens, 0 env hits
15. [https://luminate.org/portfolio](https://luminate.org/portfolio) — `en`, 324 tokens, 3 env hits — keywords: `solar`×2, `energy`×1

## Env-word breakdown (matched, in original language)

- `environments` × 12
- `solar` × 4
- `environmental` × 4
- `air` × 3
- `energy` × 3
- `environment` × 3
- `sustainable` × 3
- `eco-friendly` × 2
- `sustainability` × 1
- `climate` × 1
- `energy-efficient` × 1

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
