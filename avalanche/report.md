# Word Count Report: https://www.avax.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,148
- **env_word_count:** 23
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://avax.network/](https://avax.network/)

## Sources cited (pages crawled)

1. [https://avax.network/](https://avax.network/) — `en`, 1,564 tokens, 0 env hits
2. [https://avax.network/about/press](https://avax.network/about/press) — `en`, 293 tokens, 0 env hits
3. [https://avax.network/about/foundation](https://avax.network/about/foundation) — `en`, 217 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://avax.network/about](https://avax.network/about) — `en`, 940 tokens, 0 env hits
5. [https://avax.network/about/blog](https://avax.network/about/blog) — `en`, 495 tokens, 0 env hits
6. [https://avax.network/about/avalanche-avax](https://avax.network/about/avalanche-avax) — `en`, 1,907 tokens, 5 env hits — keywords: `environment`×2, `energy`×1, `environments`×1, `preserving`×1
7. [https://avax.network/about/blockchain](https://avax.network/about/blockchain) — `en`, 2,241 tokens, 2 env hits — keywords: `energy-efficient`×1, `sustainable`×1
8. [https://avax.network/about/consensus](https://avax.network/about/consensus) — `en`, 963 tokens, 0 env hits
9. [https://avax.network/about/dapps](https://avax.network/about/dapps) — `en`, 2,005 tokens, 3 env hits — keywords: `environment`×3
10. [https://avax.network/about/gas-fees](https://avax.network/about/gas-fees) — `en`, 849 tokens, 0 env hits
11. [https://avax.network/about/nfts](https://avax.network/about/nfts) — `en`, 3,080 tokens, 10 env hits — keywords: `carbon`×3, `energy`×3, `environment`×2, `ecological`×1, `eco-friendly`×1
12. [https://avax.network/about/smart-contracts](https://avax.network/about/smart-contracts) — `en`, 3,717 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
13. [https://avax.network/about/staking](https://avax.network/about/staking) — `en`, 817 tokens, 0 env hits
14. [https://avax.network/about/tokens](https://avax.network/about/tokens) — `en`, 1,300 tokens, 0 env hits
15. [https://avax.network/about/virtual-machines](https://avax.network/about/virtual-machines) — `en`, 760 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `energy` × 5
- `carbon` × 3
- `sustainable` × 2
- `environments` × 1
- `preserving` × 1
- `energy-efficient` × 1
- `ecological` × 1
- `eco-friendly` × 1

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
