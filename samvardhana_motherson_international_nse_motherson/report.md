# Word Count Report: https://www.motherson.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,724
- **env_word_count:** 57
- **env_orientation_raw:** 0.59%

## Multi-language alternates declared by site

- `en` → [https://motherson.com/](https://motherson.com/)

## Sources cited (pages crawled)

1. [https://motherson.com/](https://motherson.com/) — `en`, 814 tokens, 3 env hits — keywords: `sustainable`×1, `carbon`×1, `sustainability`×1
2. [https://motherson.com/company/sustainability-and-global-citizenship](https://motherson.com/company/sustainability-and-global-citizenship) — `en`, 31 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://motherson.com/performance/samil-investors/sustainability-and-global-citizenship1](https://motherson.com/performance/samil-investors/sustainability-and-global-citizenship1) — `en`, 131 tokens, 7 env hits — keywords: `sustainability`×3, `environmentally`×2, `sustainable`×1, `environment`×1
4. [https://motherson.com/company/sustainability-people](https://motherson.com/company/sustainability-people) — `en`, 1,118 tokens, 11 env hits — keywords: `sustainability`×4, `environment`×2, `environments`×2, `water`×2, `environmental`×1
5. [https://motherson.com/company/business-divisions/integrated-assemblies](https://motherson.com/company/business-divisions/integrated-assemblies) — `en`, 442 tokens, 2 env hits — keywords: `environment`×2
6. [https://motherson.com/company/business-divisions/logistics](https://motherson.com/company/business-divisions/logistics) — `en`, 425 tokens, 2 env hits — keywords: `sustainable`×1, `air`×1
7. [https://motherson.com/company/partnerships](https://motherson.com/company/partnerships) — `en`, 232 tokens, 0 env hits
8. [https://motherson.com/company/business-divisions/technology-industrial-solutions](https://motherson.com/company/business-divisions/technology-industrial-solutions) — `en`, 540 tokens, 0 env hits
9. [https://motherson.com/company/history](https://motherson.com/company/history) — `en`, 1,222 tokens, 0 env hits
10. [https://motherson.com/company](https://motherson.com/company) — `en`, 722 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
11. [https://motherson.com/company/business-divisions](https://motherson.com/company/business-divisions) — `en`, 732 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://motherson.com/company/global-presence](https://motherson.com/company/global-presence) — `en`, 208 tokens, 0 env hits
13. [https://motherson.com/company/business-divisions/services](https://motherson.com/company/business-divisions/services) — `en`, 690 tokens, 12 env hits — keywords: `waste`×2, `recycling`×2, `water`×1, `energy`×1, `ecologically`×1, `sustainable`×1, `environmental`×1, `environmentally`×1, `carbon`×1, `environment`×1
14. [https://motherson.com/company/business-divisions/vision-systems](https://motherson.com/company/business-divisions/vision-systems) — `en`, 820 tokens, 1 env hits — keywords: `energy`×1
15. [https://motherson.com/company/business-divisions/wiring-harness](https://motherson.com/company/business-divisions/wiring-harness) — `en`, 1,597 tokens, 14 env hits — keywords: `energy`×3, `environment`×2, `sustainable`×2, `environmental`×2, `water`×2, `waste`×1, `air`×1, `wastes`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 11
- `sustainable` × 8
- `environment` × 8
- `water` × 5
- `energy` × 5
- `environmental` × 4
- `environmentally` × 3
- `waste` × 3
- `carbon` × 2
- `environments` × 2
- `air` × 2
- `recycling` × 2
- `ecologically` × 1
- `wastes` × 1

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
