# Word Count Report: https://www.auros.global

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,407
- **env_word_count:** 11
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://auros.global/](https://auros.global/)

## Sources cited (pages crawled)

1. [https://auros.global/](https://auros.global/) — `en`, 670 tokens, 0 env hits
2. [https://auros.global/liquidity-solutions](https://auros.global/liquidity-solutions) — `en`, 520 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://auros.global/otc](https://auros.global/otc) — `en`, 691 tokens, 0 env hits
4. [https://auros.global/ventures](https://auros.global/ventures) — `en`, 401 tokens, 0 env hits
5. [https://auros.global/brand-assets](https://auros.global/brand-assets) — `en`, 423 tokens, 2 env hits — keywords: `preserve`×2
6. [https://auros.global/strategic-market-making](https://auros.global/strategic-market-making) — `en`, 346 tokens, 0 env hits
7. [https://auros.global/engineering](https://auros.global/engineering) — `en`, 618 tokens, 1 env hits — keywords: `environments`×1
8. [https://auros.global/insights](https://auros.global/insights) — `en`, 261 tokens, 0 env hits
9. [https://auros.global/proprietary-trading](https://auros.global/proprietary-trading) — `en`, 301 tokens, 0 env hits
10. [https://auros.global/team](https://auros.global/team) — `en`, 66 tokens, 0 env hits
11. [https://auros.global/defi](https://auros.global/defi) — `en`, 421 tokens, 3 env hits — keywords: `preservation`×2, `sustainable`×1
12. [https://auros.global/insights/the-block-x-auros-liquidity-mastery-series](https://auros.global/insights/the-block-x-auros-liquidity-mastery-series) — `en`, 553 tokens, 1 env hits — keywords: `erode`×1
13. [https://auros.global/insights/strategic-selection-a-practical-guide-to-choosing-the-right-market-maker](https://auros.global/insights/strategic-selection-a-practical-guide-to-choosing-the-right-market-maker) — `en`, 646 tokens, 0 env hits
14. [https://auros.global/insights/algorithmic-otc-trading-why-execution-quality-is-everything](https://auros.global/insights/algorithmic-otc-trading-why-execution-quality-is-everything) — `en`, 988 tokens, 2 env hits — keywords: `erodes`×1, `preservation`×1
15. [https://auros.global/insights/markets-in-a-breakout-year-auros-2025-milestones-and-the-roadmap-to-resilience](https://auros.global/insights/markets-in-a-breakout-year-auros-2025-milestones-and-the-roadmap-to-resilience) — `en`, 502 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `preservation` × 3
- `preserve` × 2
- `sustainable` × 2
- `sustainability` × 1
- `environments` × 1
- `erode` × 1
- `erodes` × 1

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
