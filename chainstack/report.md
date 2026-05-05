# Word Count Report: https://www.chainstack.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, zh, es (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,899
- **env_word_count:** 24
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://chainstack.com/](https://chainstack.com/)
- `zh` → [https://chainstack.com/zh/](https://chainstack.com/zh/)
- `es` → [https://chainstack.com/es/](https://chainstack.com/es/)

## Sources cited (pages crawled)

1. [https://chainstack.com/](https://chainstack.com/) — `en`, 1,568 tokens, 1 env hits — keywords: `environments`×1
2. [https://chainstack.com/about](https://chainstack.com/about) — `en`, 1,079 tokens, 1 env hits — keywords: `environments`×1
3. [https://chainstack.com/permissioned-blockchains-are-here-to-stay-and-why-ethereum-will-help-it](https://chainstack.com/permissioned-blockchains-are-here-to-stay-and-why-ethereum-will-help-it) — `en`, 1,621 tokens, 0 env hits
4. [https://chainstack.com/why-we-are-excited-about-hyperledger-fabric-2-0](https://chainstack.com/why-we-are-excited-about-hyperledger-fabric-2-0) — `en`, 1,806 tokens, 1 env hits — keywords: `environment`×1
5. [https://chainstack.com/ethereum-roadmap-2026-node-impact](https://chainstack.com/ethereum-roadmap-2026-node-impact) — `en`, 3,094 tokens, 4 env hits — keywords: `preserve`×2, `environments`×1, `environment`×1
6. [https://chainstack.com/download/exploring-the-world-of-permissioned-blockchains](https://chainstack.com/download/exploring-the-world-of-permissioned-blockchains) — `en`, 569 tokens, 0 env hits
7. [https://chainstack.com/zh/about?wg-choose-original=false](https://chainstack.com/zh/about?wg-choose-original=false) — `en`, 1,079 tokens, 1 env hits — keywords: `environments`×1
8. [https://chainstack.com/es/about?wg-choose-original=false](https://chainstack.com/es/about?wg-choose-original=false) — `en`, 1,079 tokens, 1 env hits — keywords: `environments`×1
9. [https://chainstack.com/service-providers](https://chainstack.com/service-providers) — `en`, 1,018 tokens, 3 env hits — keywords: `environments`×3
10. [https://chainstack.com/web3-builders](https://chainstack.com/web3-builders) — `en`, 886 tokens, 0 env hits
11. [https://chainstack.com/build-better-with-ronin](https://chainstack.com/build-better-with-ronin) — `en`, 1,243 tokens, 0 env hits
12. [https://chainstack.com/zh](https://chainstack.com/zh) — `?`, 0 tokens, 0 env hits
13. [https://chainstack.com/build-better-with-monad](https://chainstack.com/build-better-with-monad) — `en`, 1,487 tokens, 3 env hits — keywords: `environment`×2, `preserving`×1
14. [https://chainstack.com/labs](https://chainstack.com/labs) — `en`, 954 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://chainstack.com/ankr-vs-quicknode-end-to-end-comparison](https://chainstack.com/ankr-vs-quicknode-end-to-end-comparison) — `en`, 2,416 tokens, 8 env hits — keywords: `preserve`×2, `preserving`×2, `environments`×2, `environment`×2

## Env-word breakdown (matched, in original language)

- `environments` × 10
- `environment` × 6
- `preserve` × 4
- `preserving` × 3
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
