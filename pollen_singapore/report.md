# Word Count Report: https://www.pollen.tech

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, id, ja, th (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,353
- **env_word_count:** 16
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://www.pollen.tech](https://www.pollen.tech)
- `id` → [https://id.pollen.tech](https://id.pollen.tech)
- `ja` → [https://ja.pollen.tech](https://ja.pollen.tech)
- `th` → [https://th.pollen.tech](https://th.pollen.tech)

## Sources cited (pages crawled)

1. [https://pollen.tech/](https://pollen.tech/) — `en`, 625 tokens, 7 env hits — keywords: `sustainability`×6, `waste`×1
2. [https://pollen.tech/about](https://pollen.tech/about) — `en`, 388 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://pollen.tech/dahlia](https://pollen.tech/dahlia) — `en`, 411 tokens, 0 env hits
4. [https://pollen.tech/sage](https://pollen.tech/sage) — `en`, 371 tokens, 0 env hits
5. [https://pollen.tech/pricing](https://pollen.tech/pricing) — `en`, 492 tokens, 0 env hits
6. [https://pollen.tech/pollen-slob-index](https://pollen.tech/pollen-slob-index) — `en`, 349 tokens, 0 env hits
7. [https://pollen.tech/liquidation-management-system](https://pollen.tech/liquidation-management-system) — `en`, 296 tokens, 2 env hits — keywords: `sustainability`×1, `waste`×1
8. [https://pollen.tech/fern](https://pollen.tech/fern) — `en`, 341 tokens, 1 env hits — keywords: `waste-free`×1
9. [https://pollen.tech/pollen-direct](https://pollen.tech/pollen-direct) — `en`, 191 tokens, 0 env hits
10. [https://pollen.tech/press](https://pollen.tech/press) — `en`, 252 tokens, 5 env hits — keywords: `sustainability`×4, `sustainable`×1
11. [https://pollen.tech/lily](https://pollen.tech/lily) — `en`, 265 tokens, 0 env hits
12. [https://pollen.tech/coming-soon](https://pollen.tech/coming-soon) — `en`, 62 tokens, 0 env hits
13. [https://pollen.tech/template-pages/changelog](https://pollen.tech/template-pages/changelog) — `en`, 53 tokens, 0 env hits
14. [https://pollen.tech/template-pages/licenses](https://pollen.tech/template-pages/licenses) — `en`, 194 tokens, 0 env hits
15. [https://pollen.tech/order-confirmation](https://pollen.tech/order-confirmation) — `en`, 63 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 12
- `waste` × 2
- `waste-free` × 1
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
