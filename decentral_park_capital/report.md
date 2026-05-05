# Word Count Report: https://www.decentralpark.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 40,461
- **env_word_count:** 26
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://decentralpark.io/](https://decentralpark.io/) — `en`, 168 tokens, 0 env hits
2. [https://decentralpark.io/about](https://decentralpark.io/about) — `en`, 128 tokens, 0 env hits
3. [https://decentralpark.io/research](https://decentralpark.io/research) — `?`, 0 tokens, 0 env hits
4. [https://decentralpark.io/team-decentral-park-capital](https://decentralpark.io/team-decentral-park-capital) — `?`, 0 tokens, 0 env hits
5. [https://decentralpark.io/articuloss](https://decentralpark.io/articuloss) — `en`, 5,607 tokens, 5 env hits — keywords: `preserving`×1, `natural`×1, `eroding`×1, `erode`×1, `environment`×1
6. [https://decentralpark.io/articuloss?e1c8473d_page=2](https://decentralpark.io/articuloss?e1c8473d_page=2) — `en`, 2,539 tokens, 2 env hits — keywords: `natural`×1, `preservation`×1
7. [https://decentralpark.io/articuloss?e1c8473d_page=1](https://decentralpark.io/articuloss?e1c8473d_page=1) — `en`, 5,607 tokens, 5 env hits — keywords: `preserving`×1, `natural`×1, `eroding`×1, `erode`×1, `environment`×1
8. [https://decentralpark.io/articuloss?e1c8473d_page=3](https://decentralpark.io/articuloss?e1c8473d_page=3) — `en`, 5,831 tokens, 3 env hits — keywords: `air`×1, `preserve`×1, `environment`×1
9. [https://decentralpark.io/articuloss?e1c8473d_page=4](https://decentralpark.io/articuloss?e1c8473d_page=4) — `en`, 9,181 tokens, 6 env hits — keywords: `environments`×2, `energy`×1, `emission`×1, `natural`×1, `environment`×1
10. [https://decentralpark.io/research/hubble-protocol-investment-thesis](https://decentralpark.io/research/hubble-protocol-investment-thesis) — `en`, 1,326 tokens, 0 env hits
11. [https://decentralpark.io/research/scaling-ethereum-an-exploration-of-layer-2-solutions](https://decentralpark.io/research/scaling-ethereum-an-exploration-of-layer-2-solutions) — `en`, 158 tokens, 0 env hits
12. [https://decentralpark.io/research/exchange-token-valuation-the-pa-ratio](https://decentralpark.io/research/exchange-token-valuation-the-pa-ratio) — `en`, 655 tokens, 0 env hits
13. [https://decentralpark.io/articuloss?e1c8473d_page=5](https://decentralpark.io/articuloss?e1c8473d_page=5) — `en`, 5,537 tokens, 0 env hits
14. [https://decentralpark.io/research/near-the-inflection-point](https://decentralpark.io/research/near-the-inflection-point) — `en`, 2,225 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
15. [https://decentralpark.io/research/special-situations-the-next-stage-of-the-great-crypto-bull-run](https://decentralpark.io/research/special-situations-the-next-stage-of-the-great-crypto-bull-run) — `en`, 1,499 tokens, 2 env hits — keywords: `environment`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `environment` × 5
- `preserving` × 2
- `eroding` × 2
- `erode` × 2
- `environments` × 2
- `sustainability` × 2
- `preservation` × 1
- `air` × 1
- `preserve` × 1
- `energy` × 1
- `emission` × 1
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
