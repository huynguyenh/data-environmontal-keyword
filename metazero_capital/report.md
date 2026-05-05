# Word Count Report: https://www.metazero.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,842
- **env_word_count:** 6
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://metazero.capital/](https://metazero.capital/)

## Sources cited (pages crawled)

1. [https://metazero.capital/](https://metazero.capital/) — `en`, 179 tokens, 0 env hits
2. [https://metazero.capital/labs](https://metazero.capital/labs) — `en`, 290 tokens, 4 env hits — keywords: `sustainable`×1, `emission`×1, `environment`×1, `preservation`×1
3. [https://metazero.capital/portfolio](https://metazero.capital/portfolio) — `en`, 37 tokens, 0 env hits
4. [https://metazero.capital/insights](https://metazero.capital/insights) — `en`, 247 tokens, 0 env hits
5. [https://metazero.capital/metazero-capital-invests-in-solstorm](https://metazero.capital/metazero-capital-invests-in-solstorm) — `en`, 448 tokens, 0 env hits
6. [https://metazero.capital/metazero-capital-invests-in-plena-finance](https://metazero.capital/metazero-capital-invests-in-plena-finance) — `en`, 532 tokens, 0 env hits
7. [https://metazero.capital/metazero-capital-invests-in-omnia-protocol](https://metazero.capital/metazero-capital-invests-in-omnia-protocol) — `en`, 463 tokens, 0 env hits
8. [https://metazero.capital/metazero-capital-invests-in-laika-ai](https://metazero.capital/metazero-capital-invests-in-laika-ai) — `en`, 533 tokens, 0 env hits
9. [https://metazero.capital/metazero-capital-invests-in-ordify](https://metazero.capital/metazero-capital-invests-in-ordify) — `en`, 472 tokens, 0 env hits
10. [https://metazero.capital/understanding-the-relationship-between-web3-and-blockchain](https://metazero.capital/understanding-the-relationship-between-web3-and-blockchain) — `en`, 587 tokens, 0 env hits
11. [https://metazero.capital/investment-thesis-part-3](https://metazero.capital/investment-thesis-part-3) — `en`, 761 tokens, 0 env hits
12. [https://metazero.capital/investment-thesis-part-2](https://metazero.capital/investment-thesis-part-2) — `en`, 692 tokens, 0 env hits
13. [https://metazero.capital/investment-thesis-part-1](https://metazero.capital/investment-thesis-part-1) — `en`, 567 tokens, 2 env hits — keywords: `environments`×1, `sustainable`×1
14. [https://metazero.capital/introducing-metazero-capital](https://metazero.capital/introducing-metazero-capital) — `en`, 428 tokens, 0 env hits
15. [https://metazero.capital/sample-blog](https://metazero.capital/sample-blog) — `en`, 606 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `emission` × 1
- `environment` × 1
- `preservation` × 1
- `environments` × 1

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
