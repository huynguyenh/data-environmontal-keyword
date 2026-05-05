# Word Count Report: https://www.mechanism.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 42,271
- **env_word_count:** 40
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://mechanism.capital/](https://mechanism.capital/)

## Sources cited (pages crawled)

1. [https://mechanism.capital/](https://mechanism.capital/) — `en`, 4,542 tokens, 0 env hits
2. [https://mechanism.capital/writings/examining-decentralized-options-platforms](https://mechanism.capital/writings/examining-decentralized-options-platforms) — `en`, 1,780 tokens, 0 env hits
3. [https://mechanism.capital/writings/nft-market-size](https://mechanism.capital/writings/nft-market-size) — `en`, 1,233 tokens, 0 env hits
4. [https://mechanism.capital/writings/supercharging-network-effects-in-crypto](https://mechanism.capital/writings/supercharging-network-effects-in-crypto) — `en`, 1,486 tokens, 1 env hits — keywords: `wasted`×1
5. [https://mechanism.capital/writings/ygg](https://mechanism.capital/writings/ygg) — `en`, 3,440 tokens, 0 env hits
6. [https://mechanism.capital/portfolio](https://mechanism.capital/portfolio) — `en`, 1,391 tokens, 0 env hits
7. [https://mechanism.capital/writings/algorithmic-stablecoins](https://mechanism.capital/writings/algorithmic-stablecoins) — `en`, 5,085 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://mechanism.capital/writings/rollups-introduction](https://mechanism.capital/writings/rollups-introduction) — `en`, 2,161 tokens, 0 env hits
9. [https://mechanism.capital/writings/our-investment-in-apptronik](https://mechanism.capital/writings/our-investment-in-apptronik) — `en`, 4,689 tokens, 14 env hits — keywords: `environments`×8, `energy`×5, `wasted`×1
10. [https://mechanism.capital/writings/liquidity-targeting](https://mechanism.capital/writings/liquidity-targeting) — `en`, 2,851 tokens, 14 env hits — keywords: `emissions`×11, `emission`×1, `wasteful`×1, `conserved`×1
11. [https://mechanism.capital/writings/the-bitcoin-liquidity-crisis-why-the-market-needs-zeus-network-now](https://mechanism.capital/writings/the-bitcoin-liquidity-crisis-why-the-market-needs-zeus-network-now) — `en`, 2,691 tokens, 6 env hits — keywords: `environment`×4, `preserving`×1, `environments`×1
12. [https://mechanism.capital/writings/introducing-mechanism-capital](https://mechanism.capital/writings/introducing-mechanism-capital) — `en`, 697 tokens, 0 env hits
13. [https://mechanism.capital/writings/breaking-the-trance-crypto-gaming](https://mechanism.capital/writings/breaking-the-trance-crypto-gaming) — `en`, 3,028 tokens, 1 env hits — keywords: `natural`×1
14. [https://mechanism.capital/writings](https://mechanism.capital/writings) — `en`, 4,007 tokens, 0 env hits
15. [https://mechanism.capital/writings/yfi-frameworks-for-fundamental-valuation](https://mechanism.capital/writings/yfi-frameworks-for-fundamental-valuation) — `en`, 3,190 tokens, 3 env hits — keywords: `emission`×1, `sustainable`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `emissions` × 11
- `environments` × 9
- `energy` × 5
- `environment` × 4
- `wasted` × 2
- `sustainable` × 2
- `emission` × 2
- `natural` × 2
- `wasteful` × 1
- `conserved` × 1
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
