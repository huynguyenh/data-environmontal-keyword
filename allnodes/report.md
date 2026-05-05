# Word Count Report: https://www.allnodes.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,733
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://allnodes.com/](https://allnodes.com/)

## Sources cited (pages crawled)

1. [https://allnodes.com/](https://allnodes.com/) — `en`, 1,662 tokens, 0 env hits
2. [https://allnodes.com/about](https://allnodes.com/about) — `en`, 625 tokens, 0 env hits
3. [https://allnodes.com/monitor](https://allnodes.com/monitor) — `unknown`, 0 tokens, 0 env hits
4. [https://allnodes.com/stakerecover](https://allnodes.com/stakerecover) — `en`, 1,682 tokens, 0 env hits
5. [https://allnodes.com/hosting/solana](https://allnodes.com/hosting/solana) — `en`, 961 tokens, 3 env hits — keywords: `energy`×2, `solarius`×1
6. [https://allnodes.com/steth/staking](https://allnodes.com/steth/staking) — `en`, 417 tokens, 0 env hits
7. [https://allnodes.com/tendermint-transparency](https://allnodes.com/tendermint-transparency) — `en`, 137 tokens, 0 env hits
8. [https://allnodes.com/pricing](https://allnodes.com/pricing) — `en`, 782 tokens, 0 env hits
9. [https://allnodes.com/cup](https://allnodes.com/cup) — `mixed`, 4 tokens, 0 env hits
10. [https://allnodes.com/atom/staking](https://allnodes.com/atom/staking) — `en`, 133 tokens, 0 env hits
11. [https://allnodes.com/eth2/staking](https://allnodes.com/eth2/staking) — `en`, 282 tokens, 0 env hits
12. [https://allnodes.com/eth/staking](https://allnodes.com/eth/staking) — `en`, 282 tokens, 0 env hits
13. [https://allnodes.com/pufeth/staking](https://allnodes.com/pufeth/staking) — `en`, 370 tokens, 0 env hits
14. [https://allnodes.com/gno/staking](https://allnodes.com/gno/staking) — `en`, 210 tokens, 0 env hits
15. [https://allnodes.com/pol/staking](https://allnodes.com/pol/staking) — `en`, 186 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `solarius` × 1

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
