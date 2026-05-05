# Word Count Report: https://www.really.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,311
- **env_word_count:** 4
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://really.sg/](https://really.sg/)

## Sources cited (pages crawled)

1. [https://really.sg/](https://really.sg/) — `en`, 369 tokens, 0 env hits
2. [https://really.sg/about-us-really-singapore](https://really.sg/about-us-really-singapore) — `en`, 264 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://really.sg/how-to-navigate-your-funding-options-as-a-young-sme-dealing-with-the-impact-of-covid-19](https://really.sg/how-to-navigate-your-funding-options-as-a-young-sme-dealing-with-the-impact-of-covid-19) — `en`, 792 tokens, 0 env hits
4. [https://really.sg/solutions/request-management](https://really.sg/solutions/request-management) — `en`, 169 tokens, 0 env hits
5. [https://really.sg/solutions/escreens](https://really.sg/solutions/escreens) — `en`, 230 tokens, 0 env hits
6. [https://really.sg/solutions](https://really.sg/solutions) — `en`, 265 tokens, 0 env hits
7. [https://really.sg/solutions/inventory-management](https://really.sg/solutions/inventory-management) — `en`, 178 tokens, 0 env hits
8. [https://really.sg/solutions/work-orders](https://really.sg/solutions/work-orders) — `en`, 170 tokens, 0 env hits
9. [https://really.sg/solutions/vendor-management](https://really.sg/solutions/vendor-management) — `en`, 185 tokens, 0 env hits
10. [https://really.sg/imda-productivity-solutions-grant](https://really.sg/imda-productivity-solutions-grant) — `en`, 305 tokens, 0 env hits
11. [https://really.sg/solutions/tender-management-2](https://really.sg/solutions/tender-management-2) — `en`, 224 tokens, 0 env hits
12. [https://really.sg/solutions/contract-management](https://really.sg/solutions/contract-management) — `en`, 177 tokens, 0 env hits
13. [https://really.sg/solutions/procurement](https://really.sg/solutions/procurement) — `en`, 192 tokens, 1 env hits — keywords: `wasting`×1
14. [https://really.sg/digital-notice-board](https://really.sg/digital-notice-board) — `en`, 297 tokens, 0 env hits
15. [https://really.sg/segments](https://really.sg/segments) — `en`, 494 tokens, 1 env hits — keywords: `landscaping`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `wasting` × 1
- `landscaping` × 1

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
