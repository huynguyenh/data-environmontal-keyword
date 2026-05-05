# Word Count Report: https://www.spartangroup.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 25,481
- **env_word_count:** 10
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://spartangroup.io/](https://spartangroup.io/)

## Sources cited (pages crawled)

1. [https://spartangroup.io/](https://spartangroup.io/) — `en`, 439 tokens, 0 env hits
2. [https://spartangroup.io/insights](https://spartangroup.io/insights) — `en`, 404 tokens, 0 env hits
3. [https://spartangroup.io/team](https://spartangroup.io/team) — `en`, 716 tokens, 0 env hits
4. [https://spartangroup.io/advisory](https://spartangroup.io/advisory) — `en`, 383 tokens, 0 env hits
5. [https://spartangroup.io/capital](https://spartangroup.io/capital) — `en`, 3,107 tokens, 0 env hits
6. [https://spartangroup.io/404](https://spartangroup.io/404) — `?`, 0 tokens, 0 env hits
7. [https://spartangroup.io/insights/republican-victory-ushers-in-a-new-era-for-crypto](https://spartangroup.io/insights/republican-victory-ushers-in-a-new-era-for-crypto) — `en`, 2,862 tokens, 2 env hits — keywords: `environment`×2
8. [https://spartangroup.io/insights/all](https://spartangroup.io/insights/all) — `en`, 1,274 tokens, 0 env hits
9. [https://spartangroup.io/insights/ai-agents-and-the-next-wave-of-onchain-demand](https://spartangroup.io/insights/ai-agents-and-the-next-wave-of-onchain-demand) — `en`, 2,640 tokens, 0 env hits
10. [https://spartangroup.io/insights/defi-s-institutional-inflection-point](https://spartangroup.io/insights/defi-s-institutional-inflection-point) — `en`, 2,210 tokens, 2 env hits — keywords: `environment`×2
11. [https://spartangroup.io/insights/tokenized-equities-and-hip-3-bringing-stocks-onchain](https://spartangroup.io/insights/tokenized-equities-and-hip-3-bringing-stocks-onchain) — `en`, 1,566 tokens, 4 env hits — keywords: `environment`×2, `natural`×2
12. [https://spartangroup.io/insights/prediction-markets-as-emerging-financial-infrastructure](https://spartangroup.io/insights/prediction-markets-as-emerging-financial-infrastructure) — `en`, 2,510 tokens, 0 env hits
13. [https://spartangroup.io/insights/2025-the-privacy-reemergence](https://spartangroup.io/insights/2025-the-privacy-reemergence) — `en`, 2,966 tokens, 2 env hits — keywords: `climate`×2
14. [https://spartangroup.io/insights/mach-speed-megaeth-the-world-s-first-real-time-blockchain](https://spartangroup.io/insights/mach-speed-megaeth-the-world-s-first-real-time-blockchain) — `en`, 2,340 tokens, 0 env hits
15. [https://spartangroup.io/insights/plasma-layer-1-innovation-drives-stablecoin-growth](https://spartangroup.io/insights/plasma-layer-1-innovation-drives-stablecoin-growth) — `en`, 2,064 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `natural` × 2
- `climate` × 2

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
