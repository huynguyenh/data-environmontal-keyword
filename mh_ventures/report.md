# Word Count Report: https://www.mhventures.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,511
- **env_word_count:** 115
- **env_orientation_raw:** 1.53%

## Multi-language alternates declared by site

- `en` → [https://mhventures.io/](https://mhventures.io/)

## Sources cited (pages crawled)

1. [https://mhventures.io/](https://mhventures.io/) — `en`, 228 tokens, 1 env hits — keywords: `energy`×1
2. [https://mhventures.io/about](https://mhventures.io/about) — `en`, 255 tokens, 0 env hits
3. [https://mhventures.io/brand-guidelines](https://mhventures.io/brand-guidelines) — `en`, 545 tokens, 1 env hits — keywords: `environments`×1
4. [https://mhventures.io/team](https://mhventures.io/team) — `en`, 130 tokens, 0 env hits
5. [https://mhventures.io/insights](https://mhventures.io/insights) — `en`, 423 tokens, 2 env hits — keywords: `energy`×2
6. [https://mhventures.io/advisory](https://mhventures.io/advisory) — `en`, 370 tokens, 0 env hits
7. [https://mhventures.io/funds1](https://mhventures.io/funds1) — `en`, 286 tokens, 1 env hits — keywords: `energy`×1
8. [https://mhventures.io/validator](https://mhventures.io/validator) — `en`, 337 tokens, 0 env hits
9. [https://mhventures.io/portfolio](https://mhventures.io/portfolio) — `en`, 294 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
10. [https://mhventures.io/institutional-management](https://mhventures.io/institutional-management) — `en`, 453 tokens, 1 env hits — keywords: `environment`×1
11. [https://mhventures.io/funds2](https://mhventures.io/funds2) — `en`, 276 tokens, 0 env hits
12. [https://mhventures.io/marketmaking](https://mhventures.io/marketmaking) — `en`, 369 tokens, 0 env hits
13. [https://mhventures.io/insights/pharos-secures-8m-in-seed-funding-to-accelerate-development-of-its-ultra-fast-full-stack-parallel-layer-1-blockchain](https://mhventures.io/insights/pharos-secures-8m-in-seed-funding-to-accelerate-development-of-its-ultra-fast-full-stack-parallel-layer-1-blockchain) — `en`, 528 tokens, 0 env hits
14. [https://mhventures.io/insights/depin-research](https://mhventures.io/insights/depin-research) — `en`, 1,164 tokens, 1 env hits — keywords: `energy`×1
15. [https://mhventures.io/insights/crypto-x-energy-research](https://mhventures.io/insights/crypto-x-energy-research) — `en`, 1,853 tokens, 106 env hits — keywords: `energy`×71, `solar`×11, `carbon`×7, `recycling`×6, `sustainable`×2, `environmental`×2, `air`×2, `climate`×1, `water`×1, `environmentally-friendly`×1, `energy-efficient`×1, `emissions`×1

## Env-word breakdown (matched, in original language)

- `energy` × 77
- `solar` × 11
- `carbon` × 7
- `recycling` × 6
- `environment` × 2
- `sustainable` × 2
- `environmental` × 2
- `air` × 2
- `environments` × 1
- `climate` × 1
- `water` × 1
- `environmentally-friendly` × 1
- `energy-efficient` × 1
- `emissions` × 1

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
