# Word Count Report: https://www.rafflesconnect.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 11,681
- **env_word_count:** 11
- **env_orientation_raw:** 0.09%

## Sources cited (pages crawled)

1. [https://rafflesconnect.com/](https://rafflesconnect.com/) — `en`, 248 tokens, 0 env hits
2. [https://rafflesconnect.com/features](https://rafflesconnect.com/features) — `en`, 282 tokens, 0 env hits
3. [https://rafflesconnect.com/our-solutions](https://rafflesconnect.com/our-solutions) — `en`, 129 tokens, 0 env hits
4. [https://rafflesconnect.com/others](https://rafflesconnect.com/others) — `en`, 1,148 tokens, 3 env hits — keywords: `environment`×2, `natural`×1
5. [https://rafflesconnect.com/covid-19-tests-vietnam](https://rafflesconnect.com/covid-19-tests-vietnam) — `en`, 547 tokens, 0 env hits
6. [https://rafflesconnect.com/sys/vaccination-static](https://rafflesconnect.com/sys/vaccination-static) — `en`, 971 tokens, 4 env hits — keywords: `contaminated`×2, `air`×1, `water`×1
7. [https://rafflesconnect.com/covid-19-tests](https://rafflesconnect.com/covid-19-tests) — `en`, 845 tokens, 0 env hits
8. [https://rafflesconnect.com/personal-data-protection-notice](https://rafflesconnect.com/personal-data-protection-notice) — `en`, 1,670 tokens, 0 env hits
9. [https://rafflesconnect.com/health-resources](https://rafflesconnect.com/health-resources) — `en`, 540 tokens, 0 env hits
10. [https://rafflesconnect.com/teleconsultation](https://rafflesconnect.com/teleconsultation) — `en`, 351 tokens, 0 env hits
11. [https://rafflesconnect.com/sys/health-screening-static](https://rafflesconnect.com/sys/health-screening-static) — `en`, 906 tokens, 0 env hits
12. [https://rafflesconnect.com/care-for-businesses](https://rafflesconnect.com/care-for-businesses) — `en`, 22 tokens, 0 env hits
13. [https://rafflesconnect.com/sys/covid-19-tests-static](https://rafflesconnect.com/sys/covid-19-tests-static) — `en`, 771 tokens, 0 env hits
14. [https://rafflesconnect.com/health-screening](https://rafflesconnect.com/health-screening) — `en`, 2,122 tokens, 0 env hits
15. [https://rafflesconnect.com/vaccination](https://rafflesconnect.com/vaccination) — `en`, 1,129 tokens, 4 env hits — keywords: `contaminated`×2, `water`×1, `air`×1

## Env-word breakdown (matched, in original language)

- `contaminated` × 4
- `environment` × 2
- `air` × 2
- `water` × 2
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
