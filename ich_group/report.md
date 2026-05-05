# Word Count Report: https://www.ich-group.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,516
- **env_word_count:** 29
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://ich-group.com/](https://ich-group.com/)

## Sources cited (pages crawled)

1. [https://ich-group.com/](https://ich-group.com/) — `en`, 188 tokens, 0 env hits
2. [https://ich-group.com/about-us](https://ich-group.com/about-us) — `en`, 518 tokens, 0 env hits
3. [https://ich-group.com/newsletters](https://ich-group.com/newsletters) — `en`, 1,297 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
4. [https://ich-group.com/newsletters/businesses-have-a-responsibility-towards-the-whole-of-society](https://ich-group.com/newsletters/businesses-have-a-responsibility-towards-the-whole-of-society) — `en`, 593 tokens, 8 env hits — keywords: `natural`×3, `environment`×2, `sustainable`×2, `sustainability`×1
5. [https://ich-group.com/csr](https://ich-group.com/csr) — `en`, 449 tokens, 0 env hits
6. [https://ich-group.com/media](https://ich-group.com/media) — `en`, 185 tokens, 0 env hits
7. [https://ich-group.com/ich-philosophy](https://ich-group.com/ich-philosophy) — `en`, 319 tokens, 0 env hits
8. [https://ich-group.com/newsletters/trump-and-technology](https://ich-group.com/newsletters/trump-and-technology) — `en`, 187 tokens, 0 env hits
9. [https://ich-group.com/newsletters/q2-2026-investment-outlook-capital-rebalancing-and-currency-regime-shift](https://ich-group.com/newsletters/q2-2026-investment-outlook-capital-rebalancing-and-currency-regime-shift) — `en`, 1,238 tokens, 7 env hits — keywords: `energy`×6, `natural`×1
10. [https://ich-group.com/newsletters/miraiichi-2026](https://ich-group.com/newsletters/miraiichi-2026) — `en`, 612 tokens, 0 env hits
11. [https://ich-group.com/newsletters/q4-2025-investment-outlook-low-volatility-high-tension](https://ich-group.com/newsletters/q4-2025-investment-outlook-low-volatility-high-tension) — `en`, 677 tokens, 0 env hits
12. [https://ich-group.com/newsletters/q3-2025-investment-outlook-from-trade-war-to-economic-war](https://ich-group.com/newsletters/q3-2025-investment-outlook-from-trade-war-to-economic-war) — `en`, 620 tokens, 3 env hits — keywords: `erosion`×1, `energy`×1, `environment`×1
13. [https://ich-group.com/newsletters/q2-2025-investment-outlook-the-waning-cycle-of-us-dominance](https://ich-group.com/newsletters/q2-2025-investment-outlook-the-waning-cycle-of-us-dominance) — `en`, 532 tokens, 3 env hits — keywords: `erosion`×1, `eroding`×1, `preserving`×1
14. [https://ich-group.com/newsletters/trump-2-0](https://ich-group.com/newsletters/trump-2-0) — `en`, 727 tokens, 4 env hits — keywords: `sustainable`×3, `energy`×1
15. [https://ich-group.com/newsletters/313-youth-day](https://ich-group.com/newsletters/313-youth-day) — `en`, 374 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `energy` × 9
- `environment` × 6
- `sustainable` × 5
- `natural` × 4
- `erosion` × 2
- `sustainability` × 1
- `eroding` × 1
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
