# Word Count Report: https://www.newlayer.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,943
- **env_word_count:** 68
- **env_orientation_raw:** 1.72%

## Multi-language alternates declared by site

- `en` → [https://newlayer.capital/](https://newlayer.capital/)

## Sources cited (pages crawled)

1. [https://newlayer.capital/](https://newlayer.capital/) — `en`, 406 tokens, 7 env hits — keywords: `energy`×4, `sustainable`×3
2. [https://newlayer.capital/about-us](https://newlayer.capital/about-us) — `en`, 822 tokens, 8 env hits — keywords: `energy`×8
3. [https://newlayer.capital/new-layer-capital-invests-in-sustainable-bitcoin-protocols-1-5m-seed-round-led-by-blackpine](https://newlayer.capital/new-layer-capital-invests-in-sustainable-bitcoin-protocols-1-5m-seed-round-led-by-blackpine) — `en`, 213 tokens, 10 env hits — keywords: `sustainable`×4, `carbon`×3, `energy`×2, `climate`×1
4. [https://newlayer.capital/ethos](https://newlayer.capital/ethos) — `en`, 560 tokens, 11 env hits — keywords: `energy`×10, `sustainable`×1
5. [https://newlayer.capital/investors](https://newlayer.capital/investors) — `en`, 293 tokens, 1 env hits — keywords: `energy`×1
6. [https://newlayer.capital/new-layer-capital-invests-in-block-greens-3-7-million-round-led-by-founders-fund](https://newlayer.capital/new-layer-capital-invests-in-block-greens-3-7-million-round-led-by-founders-fund) — `en`, 262 tokens, 10 env hits — keywords: `sustainability`×4, `energy`×3, `sustainable`×2, `waste`×1
7. [https://newlayer.capital/new-layer-capital-invests-in-xverses-4-0m-seed-round](https://newlayer.capital/new-layer-capital-invests-in-xverses-4-0m-seed-round) — `en`, 116 tokens, 0 env hits
8. [https://newlayer.capital/new-layer-capital-invests-in-vespene-energys-4-3-million-seed-round-led-by-polychain-capital](https://newlayer.capital/new-layer-capital-invests-in-vespene-energys-4-3-million-seed-round-led-by-polychain-capital) — `en`, 182 tokens, 8 env hits — keywords: `energy`×6, `waste`×1, `emissions`×1
9. [https://newlayer.capital/new-layer-capital-invests-in-dlc-links-1m-pre-seed-round](https://newlayer.capital/new-layer-capital-invests-in-dlc-links-1m-pre-seed-round) — `en`, 193 tokens, 0 env hits
10. [https://newlayer.capital/new-layer-capital-invests-in-moons-2-1m-pre-seed-round](https://newlayer.capital/new-layer-capital-invests-in-moons-2-1m-pre-seed-round) — `en`, 212 tokens, 0 env hits
11. [https://newlayer.capital/new-layer-capital-invests-in-wiseminings-e1-2m-seed-round-led-by-noia-capital](https://newlayer.capital/new-layer-capital-invests-in-wiseminings-e1-2m-seed-round-led-by-noia-capital) — `en`, 166 tokens, 4 env hits — keywords: `energy`×2, `water`×1, `sustainability`×1
12. [https://newlayer.capital/coming-soon](https://newlayer.capital/coming-soon) — `mixed`, 5 tokens, 0 env hits
13. [https://newlayer.capital/category/uncategorized](https://newlayer.capital/category/uncategorized) — `en`, 513 tokens, 9 env hits — keywords: `sustainable`×4, `energy`×2, `waste`×1, `carbon`×1, `climate`×1

## Env-word breakdown (matched, in original language)

- `energy` × 38
- `sustainable` × 14
- `sustainability` × 5
- `carbon` × 4
- `waste` × 3
- `climate` × 2
- `emissions` × 1
- `water` × 1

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
