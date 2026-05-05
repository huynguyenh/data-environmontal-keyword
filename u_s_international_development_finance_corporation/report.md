# Word Count Report: https://www.dfc.gov

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,019
- **env_word_count:** 93
- **env_orientation_raw:** 1.16%

## Multi-language alternates declared by site

- `en` → [https://dfc.gov/](https://dfc.gov/)

## Sources cited (pages crawled)

1. [https://dfc.gov/](https://dfc.gov/) — `en`, 231 tokens, 2 env hits — keywords: `energy`×2
2. [https://dfc.gov/our-impact/transparency](https://dfc.gov/our-impact/transparency) — `en`, 1,056 tokens, 4 env hits — keywords: `environmental`×4
3. [https://dfc.gov/our-impact/reports](https://dfc.gov/our-impact/reports) — `en`, 94 tokens, 0 env hits
4. [https://dfc.gov/our-impact/our-work](https://dfc.gov/our-impact/our-work) — `en`, 352 tokens, 7 env hits — keywords: `energy`×7
5. [https://dfc.gov/our-impact/approach-to-impact](https://dfc.gov/our-impact/approach-to-impact) — `en`, 186 tokens, 1 env hits — keywords: `energy`×1
6. [https://dfc.gov/who-we-are/about-us](https://dfc.gov/who-we-are/about-us) — `en`, 388 tokens, 0 env hits
7. [https://dfc.gov/our-impact/transparency/independent-accountability-mechanism](https://dfc.gov/our-impact/transparency/independent-accountability-mechanism) — `en`, 1,127 tokens, 9 env hits — keywords: `environmental`×4, `energy`×2, `environmentally`×1, `sustainable`×1, `fertilizer`×1
8. [https://dfc.gov/our-impact/dfc-transaction-data](https://dfc.gov/our-impact/dfc-transaction-data) — `en`, 220 tokens, 1 env hits — keywords: `environmental`×1
9. [https://dfc.gov/our-impact/transaction-data](https://dfc.gov/our-impact/transaction-data) — `en`, 220 tokens, 1 env hits — keywords: `environmental`×1
10. [https://dfc.gov/our-impact-transparency-independent-accountability-mechanism/accountability-resources](https://dfc.gov/our-impact-transparency-independent-accountability-mechanism/accountability-resources) — `en`, 232 tokens, 5 env hits — keywords: `energy`×2, `environments`×1, `environmental`×1, `sustainable`×1
11. [https://dfc.gov/our-impact-transparency-independent-accountability-mechanism-accountability-resources/compliance](https://dfc.gov/our-impact-transparency-independent-accountability-mechanism-accountability-resources/compliance) — `en`, 499 tokens, 5 env hits — keywords: `environmental`×4, `environment`×1
12. [https://dfc.gov/our-impact-transparency-independent-accountability-mechanism-accountability-resources/problem](https://dfc.gov/our-impact-transparency-independent-accountability-mechanism-accountability-resources/problem) — `en`, 566 tokens, 0 env hits
13. [https://dfc.gov/who-we-are-office-accountability-public-registry-cases/assessment-opics-environmental-and-social](https://dfc.gov/who-we-are-office-accountability-public-registry-cases/assessment-opics-environmental-and-social) — `en`, 68 tokens, 2 env hits — keywords: `environmental`×2
14. [https://dfc.gov/what-we-offer-eligibility-our-investment-policies/environmental-and-social-impact-assessments](https://dfc.gov/what-we-offer-eligibility-our-investment-policies/environmental-and-social-impact-assessments) — `en`, 979 tokens, 56 env hits — keywords: `environmental`×50, `fertilizer`×2, `environment`×2, `energy`×1, `water`×1
15. [https://dfc.gov/our-impact-transparency/information-quality-guidelines](https://dfc.gov/our-impact-transparency/information-quality-guidelines) — `en`, 1,801 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 67
- `energy` × 15
- `fertilizer` × 3
- `environment` × 3
- `sustainable` × 2
- `environmentally` × 1
- `environments` × 1
- `water` × 1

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
