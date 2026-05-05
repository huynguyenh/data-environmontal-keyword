# Word Count Report: https://www.xyz.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,393
- **env_word_count:** 8
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://xyz.vc/](https://xyz.vc/)

## Sources cited (pages crawled)

1. [https://xyz.vc/](https://xyz.vc/) — `en`, 188 tokens, 0 env hits
2. [https://xyz.vc/values](https://xyz.vc/values) — `en`, 409 tokens, 0 env hits
3. [https://xyz.vc/theorems/nominal-a-dual-use-love-story-accelerating-american-mission-critical-industrial-systems](https://xyz.vc/theorems/nominal-a-dual-use-love-story-accelerating-american-mission-critical-industrial-systems) — `en`, 622 tokens, 3 env hits — keywords: `energy`×3
4. [https://xyz.vc/theorems/manifest-sbomsoftware-bill-of-materials-security-for-the-worlds-mission-critical-organizations](https://xyz.vc/theorems/manifest-sbomsoftware-bill-of-materials-security-for-the-worlds-mission-critical-organizations) — `en`, 576 tokens, 0 env hits
5. [https://xyz.vc/theorems/sanishlegioninterview](https://xyz.vc/theorems/sanishlegioninterview) — `en`, 782 tokens, 0 env hits
6. [https://xyz.vc/theorems/annoucingxyz](https://xyz.vc/theorems/annoucingxyz) — `en`, 941 tokens, 1 env hits — keywords: `energy`×1
7. [https://xyz.vc/portfolio](https://xyz.vc/portfolio) — `en`, 41 tokens, 0 env hits
8. [https://xyz.vc/connect](https://xyz.vc/connect) — `fr`, 12 tokens, 0 env hits
9. [https://xyz.vc/team](https://xyz.vc/team) — `en`, 83 tokens, 0 env hits
10. [https://xyz.vc/theorems](https://xyz.vc/theorems) — `en`, 887 tokens, 2 env hits — keywords: `energy`×2
11. [https://xyz.vc/theorems/venn-finally-a-modern-banking-platform-for-canadian-businesses](https://xyz.vc/theorems/venn-finally-a-modern-banking-platform-for-canadian-businesses) — `en`, 543 tokens, 0 env hits
12. [https://xyz.vc/theorems/cavela-making-any-product-possible-amp-remaking-e-commerce](https://xyz.vc/theorems/cavela-making-any-product-possible-amp-remaking-e-commerce) — `en`, 702 tokens, 0 env hits
13. [https://xyz.vc/theorems/radiant-graph-leveraging-patient-data-for-better-health-care-services-and-outcomes](https://xyz.vc/theorems/radiant-graph-leveraging-patient-data-for-better-health-care-services-and-outcomes) — `en`, 441 tokens, 0 env hits
14. [https://xyz.vc/theorems/apex-revolutionizing-the-space-economy-with-the-fastest-delivery-of-transparently-priced-and-reliable-spacecraft-platforms](https://xyz.vc/theorems/apex-revolutionizing-the-space-economy-with-the-fastest-delivery-of-transparently-priced-and-reliable-spacecraft-platforms) — `en`, 589 tokens, 0 env hits
15. [https://xyz.vc/theorems/dust-leveraging-llms-for-internal-company-knowledge-to-make-work-work-better-for-smart-teams](https://xyz.vc/theorems/dust-leveraging-llms-for-internal-company-knowledge-to-make-work-work-better-for-smart-teams) — `en`, 577 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `environment` × 2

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
