# Word Count Report: https://token-ventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 25,250
- **env_word_count:** 44
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://token-ventures.com/](https://token-ventures.com/)

## Sources cited (pages crawled)

1. [https://token-ventures.com/](https://token-ventures.com/) — `en`, 811 tokens, 1 env hits — keywords: `energy`×1
2. [https://token-ventures.com/blog](https://token-ventures.com/blog) — `en`, 86 tokens, 0 env hits
3. [https://token-ventures.com/crypto-areas-watchlist-2026](https://token-ventures.com/crypto-areas-watchlist-2026) — `en`, 1,883 tokens, 7 env hits — keywords: `environment`×2, `sustainable`×2, `environments`×1, `emissions`×1, `watershed`×1
4. [https://token-ventures.com/prediction-markets-market-primitive-multilayer-infrastructure](https://token-ventures.com/prediction-markets-market-primitive-multilayer-infrastructure) — `en`, 3,849 tokens, 6 env hits — keywords: `natural`×2, `environments`×2, `climate`×1, `recycling`×1
5. [https://token-ventures.com/macro-outlook-2026-inflation-geopolitical-friction](https://token-ventures.com/macro-outlook-2026-inflation-geopolitical-friction) — `en`, 2,308 tokens, 8 env hits — keywords: `energy`×5, `environment`×3
6. [https://token-ventures.com/how-tokenization-transforms-passive-assets-into-productive-capital](https://token-ventures.com/how-tokenization-transforms-passive-assets-into-productive-capital) — `en`, 2,450 tokens, 4 env hits — keywords: `natural`×1, `sustainable`×1, `environment`×1, `environments`×1
7. [https://token-ventures.com/what-is-mev-and-mev-bots](https://token-ventures.com/what-is-mev-and-mev-bots) — `en`, 2,734 tokens, 3 env hits — keywords: `toxic`×3
8. [https://token-ventures.com/solana-internet-capital-markets](https://token-ventures.com/solana-internet-capital-markets) — `en`, 4,328 tokens, 6 env hits — keywords: `environment`×4, `sustainable`×2
9. [https://token-ventures.com/internet-capital-markets](https://token-ventures.com/internet-capital-markets) — `en`, 2,705 tokens, 3 env hits — keywords: `sustainable`×3
10. [https://token-ventures.com/rise-of-depin-new-real-world-economy](https://token-ventures.com/rise-of-depin-new-real-world-economy) — `en`, 2,464 tokens, 4 env hits — keywords: `air`×2, `energy`×1, `sustainable`×1
11. [https://token-ventures.com/are-blockchains-ready-for-tradfi-or-is-it-the-other-way-round](https://token-ventures.com/are-blockchains-ready-for-tradfi-or-is-it-the-other-way-round) — `en`, 1,632 tokens, 2 env hits — keywords: `environment`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 11
- `sustainable` × 9
- `energy` × 8
- `environments` × 4
- `natural` × 3
- `toxic` × 3
- `air` × 2
- `emissions` × 1
- `watershed` × 1
- `climate` × 1
- `recycling` × 1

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
