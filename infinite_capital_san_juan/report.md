# Word Count Report: https://infinite.xyz

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,164
- **env_word_count:** 27
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://infinite.xyz/](https://infinite.xyz/)

## Sources cited (pages crawled)

1. [https://infinite.xyz/](https://infinite.xyz/) — `en`, 299 tokens, 1 env hits — keywords: `energy`×1
2. [https://infinite.xyz/thesis](https://infinite.xyz/thesis) — `en`, 783 tokens, 3 env hits — keywords: `air`×1, `waters`×1, `solar`×1
3. [https://infinite.xyz/portfolio](https://infinite.xyz/portfolio) — `en`, 1,527 tokens, 6 env hits — keywords: `energy`×3, `energy-efficient`×2, `environments`×1
4. [https://infinite.xyz/decentralization](https://infinite.xyz/decentralization) — `en`, 2,020 tokens, 1 env hits — keywords: `energy`×1
5. [https://infinite.xyz/deep-tech](https://infinite.xyz/deep-tech) — `en`, 1,527 tokens, 6 env hits — keywords: `energy`×3, `energy-efficient`×2, `environments`×1
6. [https://infinite.xyz/news](https://infinite.xyz/news) — `en`, 3,032 tokens, 10 env hits — keywords: `energy`×4, `air`×4, `pollution-free`×2
7. [https://infinite.xyz/labs](https://infinite.xyz/labs) — `en`, 484 tokens, 0 env hits
8. [https://infinite.xyz/important-disclosures](https://infinite.xyz/important-disclosures) — `en`, 335 tokens, 0 env hits
9. [https://infinite.xyz/team](https://infinite.xyz/team) — `en`, 61 tokens, 0 env hits
10. [https://infinite.xyz/news-posts/off-the-grid-developer-gunzilla-games-secures-27-6m-for-its-blockchain-based-digital-economy-platform](https://infinite.xyz/news-posts/off-the-grid-developer-gunzilla-games-secures-27-6m-for-its-blockchain-based-digital-economy-platform) — `en`, 39 tokens, 0 env hits
11. [https://infinite.xyz/news-posts/primitive-raises-9-million-in-series-a-funding-to-build-amm-discovery-platform](https://infinite.xyz/news-posts/primitive-raises-9-million-in-series-a-funding-to-build-amm-discovery-platform) — `en`, 37 tokens, 0 env hits
12. [https://infinite.xyz/portfolio-companies/myrta](https://infinite.xyz/portfolio-companies/myrta) — `it`, 6 tokens, 0 env hits
13. [https://infinite.xyz/portfolio-companies/valar-atomics](https://infinite.xyz/portfolio-companies/valar-atomics) — `ro`, 3 tokens, 0 env hits
14. [https://infinite.xyz/portfolio-companies/hubble-network](https://infinite.xyz/portfolio-companies/hubble-network) — `it`, 5 tokens, 0 env hits
15. [https://infinite.xyz/portfolio-companies/radical-ai-4mf37](https://infinite.xyz/portfolio-companies/radical-ai-4mf37) — `it`, 6 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 12
- `air` × 5
- `energy-efficient` × 4
- `environments` × 2
- `pollution-free` × 2
- `waters` × 1
- `solar` × 1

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
