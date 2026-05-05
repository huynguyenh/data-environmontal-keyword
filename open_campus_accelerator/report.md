# Word Count Report: https://ocx.opencampus.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,621
- **env_word_count:** 6
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://devdocs.educhain.xyz/start-building/quick-start](https://devdocs.educhain.xyz/start-building/quick-start)

## Sources cited (pages crawled)

1. [https://devdocs.educhain.xyz/start-building/quick-start](https://devdocs.educhain.xyz/start-building/quick-start) — `en`, 372 tokens, 2 env hits — keywords: `environment`×2
2. [https://devdocs.educhain.xyz/services/oracles](https://devdocs.educhain.xyz/services/oracles) — `en`, 304 tokens, 0 env hits
3. [https://devdocs.educhain.xyz/services/wallets](https://devdocs.educhain.xyz/services/wallets) — `en`, 332 tokens, 0 env hits
4. [https://devdocs.educhain.xyz/educhain/arbitrum-orbit-overview](https://devdocs.educhain.xyz/educhain/arbitrum-orbit-overview) — `en`, 326 tokens, 1 env hits — keywords: `environments`×1
5. [https://devdocs.educhain.xyz/services/relay](https://devdocs.educhain.xyz/services/relay) — `en`, 716 tokens, 0 env hits
6. [https://devdocs.educhain.xyz/services/automation-and-off-chain-data](https://devdocs.educhain.xyz/services/automation-and-off-chain-data) — `en`, 295 tokens, 1 env hits — keywords: `environment`×1
7. [https://devdocs.educhain.xyz/services/indexers](https://devdocs.educhain.xyz/services/indexers) — `en`, 575 tokens, 0 env hits
8. [https://devdocs.educhain.xyz/services/bridges](https://devdocs.educhain.xyz/services/bridges) — `en`, 194 tokens, 0 env hits
9. [https://devdocs.educhain.xyz/](https://devdocs.educhain.xyz/) — `en`, 265 tokens, 1 env hits — keywords: `environment`×1
10. [https://devdocs.educhain.xyz/educhain/block-explorer](https://devdocs.educhain.xyz/educhain/block-explorer) — `en`, 217 tokens, 0 env hits
11. [https://devdocs.educhain.xyz/start-building/open-campus-achievements-badges](https://devdocs.educhain.xyz/start-building/open-campus-achievements-badges) — `en`, 122 tokens, 0 env hits
12. [https://devdocs.educhain.xyz/support-resources/community-forum](https://devdocs.educhain.xyz/support-resources/community-forum) — `en`, 258 tokens, 1 env hits — keywords: `environment`×1
13. [https://devdocs.educhain.xyz/start-building/faucet](https://devdocs.educhain.xyz/start-building/faucet) — `en`, 306 tokens, 0 env hits
14. [https://devdocs.educhain.xyz/educhain/what-is-educhain](https://devdocs.educhain.xyz/educhain/what-is-educhain) — `en`, 217 tokens, 0 env hits
15. [https://devdocs.educhain.xyz/start-building/smart-contracts](https://devdocs.educhain.xyz/start-building/smart-contracts) — `en`, 122 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 5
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
