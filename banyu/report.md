# Word Count Report: https://www.banyu.farm

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,541
- **env_word_count:** 37
- **env_orientation_raw:** 2.40%

## Multi-language alternates declared by site

- `en` → [https://banyu.farm/](https://banyu.farm/)

## Sources cited (pages crawled)

1. [https://banyu.farm/](https://banyu.farm/) — `id`, 437 tokens, 12 env hits — keywords: `air`×10, `sustainable`×2
2. [https://banyu.farm/product-page/ceramic-flower-vase](https://banyu.farm/product-page/ceramic-flower-vase) — `en`, 71 tokens, 2 env hits — keywords: `waters`×1, `natural`×1
3. [https://banyu.farm/product-page/gracilaria-sp](https://banyu.farm/product-page/gracilaria-sp) — `en`, 64 tokens, 1 env hits — keywords: `natural`×1
4. [https://banyu.farm/product-page/non-salted](https://banyu.farm/product-page/non-salted) — `en`, 63 tokens, 0 env hits
5. [https://banyu.farm/product-page/sargassum-sp](https://banyu.farm/product-page/sargassum-sp) — `en`, 64 tokens, 2 env hits — keywords: `waters`×1, `natural`×1
6. [https://banyu.farm/product-page/ulva-lactuca](https://banyu.farm/product-page/ulva-lactuca) — `en`, 64 tokens, 2 env hits — keywords: `natural`×1, `eco-friendly`×1
7. [https://banyu.farm/product-page/salted](https://banyu.farm/product-page/salted) — `en`, 58 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1
8. [https://banyu.farm/product-page/raw-seaweed-left-semi-refined-carrageenan-right](https://banyu.farm/product-page/raw-seaweed-left-semi-refined-carrageenan-right) — `en`, 97 tokens, 1 env hits — keywords: `water`×1
9. [https://banyu.farm/product-page/eucheuma-spinosum](https://banyu.farm/product-page/eucheuma-spinosum) — `en`, 66 tokens, 1 env hits — keywords: `natural`×1
10. [https://banyu.farm/home-2-1](https://banyu.farm/home-2-1) — `en`, 59 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://banyu.farm/home-2](https://banyu.farm/home-2) — `en`, 150 tokens, 4 env hits — keywords: `eco-friendly`×3, `sustainable`×1
12. [https://banyu.farm/post/banyu-luncurkan-program-edukasi-kesadaran-air-bagi-generasi-muda](https://banyu.farm/post/banyu-luncurkan-program-edukasi-kesadaran-air-bagi-generasi-muda) — `id`, 72 tokens, 4 env hits — keywords: `air`×4
13. [https://banyu.farm/home-2-1-1](https://banyu.farm/home-2-1-1) — `en`, 44 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://banyu.farm/post/grateful-to-enter-2025-with-real-progress-from-the-field](https://banyu.farm/post/grateful-to-enter-2025-with-real-progress-from-the-field) — `en`, 160 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://banyu.farm/post/banyu-perkuat-kolaborasi-dengan-komunitas-untuk-pelestarian-sumber-air](https://banyu.farm/post/banyu-perkuat-kolaborasi-dengan-komunitas-untuk-pelestarian-sumber-air) — `id`, 72 tokens, 3 env hits — keywords: `air`×3

## Env-word breakdown (matched, in original language)

- `air` × 17
- `sustainable` × 7
- `natural` × 6
- `eco-friendly` × 4
- `waters` × 2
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
