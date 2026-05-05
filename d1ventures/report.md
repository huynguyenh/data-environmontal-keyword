# Word Count Report: https://www.d1.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,718
- **env_word_count:** 26
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://d1.ventures/](https://d1.ventures/)

## Sources cited (pages crawled)

1. [https://d1.ventures/](https://d1.ventures/) — `de`, 2 tokens, 0 env hits
2. [https://d1.ventures/writing](https://d1.ventures/writing) — `en`, 49 tokens, 0 env hits
3. [https://d1.ventures/portfolio](https://d1.ventures/portfolio) — `en`, 1,465 tokens, 1 env hits — keywords: `preserving`×1
4. [https://d1.ventures/writing/rollup-is-good-but-reddit-needs-exponential-scaling-solutions](https://d1.ventures/writing/rollup-is-good-but-reddit-needs-exponential-scaling-solutions) — `zh-cn`, 164 tokens, 0 env hits
5. [https://d1.ventures/writing/analyzing-layer2-scaling-solutions-for-defi](https://d1.ventures/writing/analyzing-layer2-scaling-solutions-for-defi) — `zh-cn`, 311 tokens, 0 env hits
6. [https://d1.ventures/writing/adieu-mon-amour](https://d1.ventures/writing/adieu-mon-amour) — `en`, 4,751 tokens, 18 env hits — keywords: `energy`×12, `emissions`×2, `natural`×1, `sustainability`×1, `emit`×1, `preserve`×1
7. [https://d1.ventures/writing/tamara-frankel-deep-dive-into-the-polkadot-and-kusama-ecosystem-the-power-of-memes-and-defi-3-0](https://d1.ventures/writing/tamara-frankel-deep-dive-into-the-polkadot-and-kusama-ecosystem-the-power-of-memes-and-defi-3-0) — `en`, 7,337 tokens, 4 env hits — keywords: `sustainable`×1, `solarbeam`×1, `sustainability`×1, `water-cooler`×1
8. [https://d1.ventures/writing/incentivized-liquidity-and-yield-farming-in-defi](https://d1.ventures/writing/incentivized-liquidity-and-yield-farming-in-defi) — `en`, 3,428 tokens, 3 env hits — keywords: `sustainable`×2, `natural`×1
9. [https://d1.ventures/writing/the-layer1-landscape-look-into-near](https://d1.ventures/writing/the-layer1-landscape-look-into-near) — `en`, 211 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 12
- `sustainable` × 3
- `emissions` × 2
- `natural` × 2
- `sustainability` × 2
- `preserving` × 1
- `emit` × 1
- `preserve` × 1
- `solarbeam` × 1
- `water-cooler` × 1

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
