# Word Count Report: https://www.thesingularity.network

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,974
- **env_word_count:** 3
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://thesingularity.network/](https://thesingularity.network/)

## Sources cited (pages crawled)

1. [https://thesingularity.network/](https://thesingularity.network/) — `en`, 195 tokens, 0 env hits
2. [https://thesingularity.network/about-us](https://thesingularity.network/about-us) — `en`, 548 tokens, 1 env hits — keywords: `preserve`×1
3. [https://thesingularity.network/old-home](https://thesingularity.network/old-home) — `en`, 548 tokens, 1 env hits — keywords: `preserve`×1
4. [https://thesingularity.network/blog](https://thesingularity.network/blog) — `tl`, 2 tokens, 0 env hits
5. [https://thesingularity.network/post/singularity-integrates-with-sablier-the-first-ever-confidential-token-vesting-streaming-solution](https://thesingularity.network/post/singularity-integrates-with-sablier-the-first-ever-confidential-token-vesting-streaming-solution) — `en`, 38 tokens, 0 env hits
6. [https://thesingularity.network/use-cases](https://thesingularity.network/use-cases) — `en`, 169 tokens, 0 env hits
7. [https://thesingularity.network/use-case-payment](https://thesingularity.network/use-case-payment) — `en`, 172 tokens, 1 env hits — keywords: `toxicity`×1
8. [https://thesingularity.network/post/singularity-launches-darkswap-institutional-on-chain-darkpool-on-base-for-confidential-execution](https://thesingularity.network/post/singularity-launches-darkswap-institutional-on-chain-darkpool-on-base-for-confidential-execution) — `en`, 40 tokens, 0 env hits
9. [https://thesingularity.network/post/singularity-darkswap-road-to-mainnet](https://thesingularity.network/post/singularity-darkswap-road-to-mainnet) — `en`, 34 tokens, 0 env hits
10. [https://thesingularity.network/post/darkswap-goes-live-on-horizen-testnet-a-new-standard-for-private-trading](https://thesingularity.network/post/darkswap-goes-live-on-horizen-testnet-a-new-standard-for-private-trading) — `en`, 42 tokens, 0 env hits
11. [https://thesingularity.network/post/trade-settlement-in-the-darkpool-from-match-to-execution](https://thesingularity.network/post/trade-settlement-in-the-darkpool-from-match-to-execution) — `en`, 39 tokens, 0 env hits
12. [https://thesingularity.network/post/inside-the-engine-how-orders-are-matched-our-darkpool](https://thesingularity.network/post/inside-the-engine-how-orders-are-matched-our-darkpool) — `en`, 39 tokens, 0 env hits
13. [https://thesingularity.network/post/darkpool-deep-dive-5-multi-party-computation-secure-matching](https://thesingularity.network/post/darkpool-deep-dive-5-multi-party-computation-secure-matching) — `en`, 38 tokens, 0 env hits
14. [https://thesingularity.network/post/why-were-swapping-darkpool-for-darkswap](https://thesingularity.network/post/why-were-swapping-darkpool-for-darkswap) — `en`, 36 tokens, 0 env hits
15. [https://thesingularity.network/post/ten-x-singularity-upgrading-privacy](https://thesingularity.network/post/ten-x-singularity-upgrading-privacy) — `en`, 34 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 2
- `toxicity` × 1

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
