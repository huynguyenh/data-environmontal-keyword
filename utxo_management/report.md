# Word Count Report: https://www.utxo.management

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,512
- **env_word_count:** 12
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://utxo.management/](https://utxo.management/)

## Sources cited (pages crawled)

1. [https://utxo.management/](https://utxo.management/) — `en`, 16 tokens, 0 env hits
2. [https://utxo.management/about](https://utxo.management/about) — `en`, 449 tokens, 0 env hits
3. [https://utxo.management/products](https://utxo.management/products) — `en`, 246 tokens, 0 env hits
4. [https://utxo.management/awards](https://utxo.management/awards) — `en`, 753 tokens, 0 env hits
5. [https://utxo.management/team](https://utxo.management/team) — `en`, 771 tokens, 0 env hits
6. [https://utxo.management/writings](https://utxo.management/writings) — `en`, 371 tokens, 0 env hits
7. [https://utxo.management/writings/bitcoin-quantum-threat-non-technical-guide](https://utxo.management/writings/bitcoin-quantum-threat-non-technical-guide) — `en`, 1,990 tokens, 2 env hits — keywords: `erode`×1, `preserve`×1
8. [https://utxo.management/disclosures/210k-capital](https://utxo.management/disclosures/210k-capital) — `en`, 1,169 tokens, 0 env hits
9. [https://utxo.management/writings/utxo-preferred-income-strategies-announcement](https://utxo.management/writings/utxo-preferred-income-strategies-announcement) — `en`, 969 tokens, 0 env hits
10. [https://utxo.management/writings/forecasting-institutional-flows-2025-2026](https://utxo.management/writings/forecasting-institutional-flows-2025-2026) — `en`, 407 tokens, 0 env hits
11. [https://utxo.management/writings/bitcoin-stablecoins-vengeance](https://utxo.management/writings/bitcoin-stablecoins-vengeance) — `en`, 2,078 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
12. [https://utxo.management/writings/state-of-the-bridges-1](https://utxo.management/writings/state-of-the-bridges-1) — `en`, 3,260 tokens, 4 env hits — keywords: `sustainable`×1, `energy`×1, `environment`×1, `preserving`×1
13. [https://utxo.management/writings/post-nashville-event-recap](https://utxo.management/writings/post-nashville-event-recap) — `en`, 2,391 tokens, 2 env hits — keywords: `environment`×1, `preserving`×1
14. [https://utxo.management/writings/utxo-management-quarterly-report](https://utxo.management/writings/utxo-management-quarterly-report) — `en`, 2,232 tokens, 0 env hits
15. [https://utxo.management/writings/utxo-investment-thesis-settlement-chain](https://utxo.management/writings/utxo-investment-thesis-settlement-chain) — `en`, 2,410 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 2
- `preserving` × 2
- `erode` × 1
- `preserve` × 1
- `environments` × 1
- `energy` × 1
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
