# Word Count Report: https://www.dat.bike

## Summary

- **crawl_status:** success
- **pages_crawled:** 8
- **language_detected:** vi
- **languages_available:** vi, en (primary: `vi`)
- **translated:** 0
- **total_word_count:** 5,717
- **env_word_count:** 23
- **env_orientation_raw:** 0.40%

## Multi-language alternates declared by site

- `vi` → [https://dat.bike/](https://dat.bike/)
- `en` → [https://dat.bike/en/home-page-en/](https://dat.bike/en/home-page-en/)

## Sources cited (pages crawled)

1. [https://dat.bike/](https://dat.bike/) — `vi`, 2,972 tokens, 14 env hits — keywords: `nước`×7, `năng lượng`×4, `bảo vệ`×2, `không khí`×1
2. [https://dat.bike/en/about-dat-bike](https://dat.bike/en/about-dat-bike) — `en`, 1,249 tokens, 6 env hits — keywords: `sustainable`×2, `polluted`×1, `air`×1, `emission-free`×1, `eco-friendly`×1
3. [https://dat.bike/product/tham-lot-san-cho-xe-quantum-s](https://dat.bike/product/tham-lot-san-cho-xe-quantum-s) — `vi`, 125 tokens, 0 env hits
4. [https://dat.bike/product/tay-dat-1-manh-xe-quantum-s](https://dat.bike/product/tay-dat-1-manh-xe-quantum-s) — `vi`, 201 tokens, 0 env hits
5. [https://dat.bike/product/bo-phu-kien-chan-bun-de-sau-quantum-s](https://dat.bike/product/bo-phu-kien-chan-bun-de-sau-quantum-s) — `vi`, 155 tokens, 0 env hits
6. [https://dat.bike/product/bo-sac-1800w](https://dat.bike/product/bo-sac-1800w) — `vi`, 220 tokens, 0 env hits
7. [https://dat.bike/product/dat-bike-quantum-s1-gia-full](https://dat.bike/product/dat-bike-quantum-s1-gia-full) — `vi`, 373 tokens, 1 env hits — keywords: `năng lượng`×1
8. [https://dat.bike/product/dat-bike-quantum-s2-gia-full](https://dat.bike/product/dat-bike-quantum-s2-gia-full) — `vi`, 422 tokens, 2 env hits — keywords: `năng lượng`×1, `nước`×1

## Env-word breakdown (matched, in original language)

- `nước` × 8
- `năng lượng` × 6
- `bảo vệ` × 2
- `sustainable` × 2
- `không khí` × 1
- `polluted` × 1
- `air` × 1
- `emission-free` × 1
- `eco-friendly` × 1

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

- Crawler: requests + BeautifulSoup, default max 8 pages, same-domain internal links only.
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
