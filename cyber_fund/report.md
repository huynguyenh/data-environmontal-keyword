# Word Count Report: https://www.cyber.fund

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 23,423
- **env_word_count:** 25
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://cyber.fund/](https://cyber.fund/)

## Sources cited (pages crawled)

1. [https://cyber.fund/](https://cyber.fund/) — `en`, 26 tokens, 0 env hits
2. [https://cyber.fund/about](https://cyber.fund/about) — `en`, 129 tokens, 0 env hits
3. [https://cyber.fund/team](https://cyber.fund/team) — `en`, 126 tokens, 0 env hits
4. [https://cyber.fund/portfolio](https://cyber.fund/portfolio) — `en`, 355 tokens, 0 env hits
5. [https://cyber.fund/content](https://cyber.fund/content) — `en`, 3,405 tokens, 0 env hits
6. [https://cyber.fund/content/introducing-cyber-fund](https://cyber.fund/content/introducing-cyber-fund) — `en`, 831 tokens, 3 env hits — keywords: `sustainable`×2, `preserve`×1
7. [https://cyber.fund/content/moto](https://cyber.fund/content/moto) — `en`, 393 tokens, 2 env hits — keywords: `sustainable`×2
8. [https://cyber.fund/content/perps](https://cyber.fund/content/perps) — `en`, 7,379 tokens, 11 env hits — keywords: `environment`×3, `waterfall`×2, `natural`×2, `toxic`×2, `energy`×1, `sustainable`×1
9. [https://cyber.fund/content/intent-economy](https://cyber.fund/content/intent-economy) — `en`, 5,955 tokens, 5 env hits — keywords: `environment`×2, `waste`×1, `ecological`×1, `natural`×1
10. [https://cyber.fund/content/why-private-credit-will-unlock-the-next-stablecoin-cycle](https://cyber.fund/content/why-private-credit-will-unlock-the-next-stablecoin-cycle) — `en`, 1,222 tokens, 0 env hits
11. [https://cyber.fund/content/simulacra-ai](https://cyber.fund/content/simulacra-ai) — `en`, 1,054 tokens, 2 env hits — keywords: `toxicity`×1, `recyclable`×1
12. [https://cyber.fund/content/the-supercycle](https://cyber.fund/content/the-supercycle) — `en`, 648 tokens, 1 env hits — keywords: `environments`×1
13. [https://cyber.fund/content/makina-the-defi-execution-engine](https://cyber.fund/content/makina-the-defi-execution-engine) — `en`, 1,320 tokens, 1 env hits — keywords: `environment`×1
14. [https://cyber.fund/content/NC](https://cyber.fund/content/NC) — `?`, 0 tokens, 0 env hits
15. [https://cyber.fund/content/mellow](https://cyber.fund/content/mellow) — `en`, 580 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `sustainable` × 5
- `natural` × 3
- `waterfall` × 2
- `toxic` × 2
- `preserve` × 1
- `energy` × 1
- `waste` × 1
- `ecological` × 1
- `toxicity` × 1
- `recyclable` × 1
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
