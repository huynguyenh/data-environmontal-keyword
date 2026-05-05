# Word Count Report: https://www.janio.asia

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 8,624
- **env_word_count:** 24
- **env_orientation_raw:** 0.28%

## Sources cited (pages crawled)

1. [https://janio.asia/](https://janio.asia/) — `en`, 983 tokens, 4 env hits — keywords: `air`×2, `sustainable`×1, `eco-friendly`×1
2. [https://janio.asia/about-us/about-janio](https://janio.asia/about-us/about-janio) — `en`, 425 tokens, 1 env hits — keywords: `air`×1
3. [https://janio.asia/about-us/news-room](https://janio.asia/about-us/news-room) — `en`, 2,561 tokens, 5 env hits — keywords: `waterfront`×2, `sustainable`×2, `air`×1
4. [https://janio.asia/about-us/life-at-janio](https://janio.asia/about-us/life-at-janio) — `en`, 3 tokens, 0 env hits
5. [https://janio.asia/about-us/locations](https://janio.asia/about-us/locations) — `en`, 1,081 tokens, 5 env hits — keywords: `environment`×4, `air`×1
6. [https://janio.asia/about-us/our-team](https://janio.asia/about-us/our-team) — `?`, 0 tokens, 0 env hits
7. [https://janio.asia/solutions/supply-chain-management/supply-chain-strategy](https://janio.asia/solutions/supply-chain-management/supply-chain-strategy) — `en`, 329 tokens, 1 env hits — keywords: `air`×1
8. [https://janio.asia/solutions/performance-management](https://janio.asia/solutions/performance-management) — `en`, 703 tokens, 1 env hits — keywords: `air`×1
9. [https://janio.asia/solutions/performance-management/control-tower](https://janio.asia/solutions/performance-management/control-tower) — `en`, 397 tokens, 2 env hits — keywords: `air`×2
10. [https://janio.asia/solutions/exceptions-management/failed-delivery](https://janio.asia/solutions/exceptions-management/failed-delivery) — `en`, 395 tokens, 1 env hits — keywords: `air`×1
11. [https://janio.asia/solutions/supply-chain-management/partner-onboarding-integration](https://janio.asia/solutions/supply-chain-management/partner-onboarding-integration) — `en`, 422 tokens, 1 env hits — keywords: `air`×1
12. [https://janio.asia/solutions/supply-chain-management](https://janio.asia/solutions/supply-chain-management) — `en`, 692 tokens, 1 env hits — keywords: `air`×1
13. [https://janio.asia/solutions/exceptions-management/aging-parcel](https://janio.asia/solutions/exceptions-management/aging-parcel) — `en`, 313 tokens, 1 env hits — keywords: `air`×1
14. [https://janio.asia/solutions/exceptions-management/claims-billing-management](https://janio.asia/solutions/exceptions-management/claims-billing-management) — `en`, 320 tokens, 1 env hits — keywords: `air`×1
15. [https://janio.asia/capabilities/value-added-services/cash-on-delivery](https://janio.asia/capabilities/value-added-services/cash-on-delivery) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 14
- `environment` × 4
- `sustainable` × 3
- `waterfront` × 2
- `eco-friendly` × 1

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
