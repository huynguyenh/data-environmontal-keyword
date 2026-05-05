# Word Count Report: https://www.maven11.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 56,296
- **env_word_count:** 34
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://maven11.com/](https://maven11.com/) — `en`, 366 tokens, 0 env hits
2. [https://maven11.com/esg](https://maven11.com/esg) — `en`, 259 tokens, 9 env hits — keywords: `sustainable`×4, `sustainability`×4, `environmental`×1
3. [https://maven11.com/publications](https://maven11.com/publications) — `en`, 1,475 tokens, 0 env hits
4. [https://maven11.com/team](https://maven11.com/team) — `en`, 3,033 tokens, 0 env hits
5. [https://maven11.com/portfolios](https://maven11.com/portfolios) — `en`, 106 tokens, 0 env hits
6. [https://maven11.com/publication/beyond-ibc](https://maven11.com/publication/beyond-ibc) — `en`, 4,754 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
7. [https://maven11.com/publication/cross-domain-thesis-setting-the-stage](https://maven11.com/publication/cross-domain-thesis-setting-the-stage) — `en`, 6,954 tokens, 2 env hits — keywords: `sustainable`×1, `waste`×1
8. [https://maven11.com/publication/from-linked-lists-to-namespace-merkle-trees](https://maven11.com/publication/from-linked-lists-to-namespace-merkle-trees) — `en`, 4,432 tokens, 2 env hits — keywords: `emission`×1, `waste`×1
9. [https://maven11.com/publication/hms-gyroscope](https://maven11.com/publication/hms-gyroscope) — `en`, 5,154 tokens, 1 env hits — keywords: `contaminate`×1
10. [https://maven11.com/publication/horatius-at-the-bridge](https://maven11.com/publication/horatius-at-the-bridge) — `en`, 7,298 tokens, 3 env hits — keywords: `natural`×2, `sustainable`×1
11. [https://maven11.com/publication/modular-mev-part-2-finality-actors-state-of-rollups-da-layer-and-cross-domain-mev](https://maven11.com/publication/modular-mev-part-2-finality-actors-state-of-rollups-da-layer-and-cross-domain-mev) — `en`, 12,278 tokens, 11 env hits — keywords: `externalities`×4, `environment`×3, `environments`×2, `waters`×1, `preserving`×1
12. [https://maven11.com/publication/our-essential-thesis](https://maven11.com/publication/our-essential-thesis) — `en`, 702 tokens, 0 env hits
13. [https://maven11.com/publication/the-application-specific-chain-thesis](https://maven11.com/publication/the-application-specific-chain-thesis) — `en`, 1,953 tokens, 1 env hits — keywords: `environment`×1
14. [https://maven11.com/publication/the-cross-domain-thesis-part-2-storage-proofs-computation-and-bloat](https://maven11.com/publication/the-cross-domain-thesis-part-2-storage-proofs-computation-and-bloat) — `en`, 4,688 tokens, 1 env hits — keywords: `natural`×1
15. [https://maven11.com/publication/the-cross-domain-thesis-part-3-1-ordering](https://maven11.com/publication/the-cross-domain-thesis-part-3-1-ordering) — `en`, 2,844 tokens, 2 env hits — keywords: `environment`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `environment` × 6
- `sustainability` × 4
- `environments` × 4
- `externalities` × 4
- `natural` × 3
- `waste` × 2
- `environmental` × 1
- `emission` × 1
- `contaminate` × 1
- `waters` × 1
- `preserving` × 1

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
