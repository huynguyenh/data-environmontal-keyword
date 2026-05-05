# Word Count Report: https://www.stag.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 15,646
- **env_word_count:** 78
- **env_orientation_raw:** 0.50%

## Multi-language alternates declared by site

- `vi` → [https://stag.vn/](https://stag.vn/)

## Sources cited (pages crawled)

1. [https://stag.vn/](https://stag.vn/) — `vi`, 616 tokens, 11 env hits — keywords: `bền vững`×6, `hệ sinh thái`×2, `nước`×2, `bảo vệ`×1
2. [https://stag.vn/about](https://stag.vn/about) — `vi`, 1,015 tokens, 10 env hits — keywords: `bền vững`×8, `môi trường`×1, `nước`×1
3. [https://stag.vn/futureflex](https://stag.vn/futureflex) — `vi`, 564 tokens, 10 env hits — keywords: `bền vững`×5, `môi trường`×2, `nước`×2, `phát triển bền vững`×1
4. [https://stag.vn/app](https://stag.vn/app) — `vi`, 89 tokens, 2 env hits — keywords: `bền vững`×2
5. [https://stag.vn/bao-mat](https://stag.vn/bao-mat) — `vi`, 2,722 tokens, 7 env hits — keywords: `bảo vệ`×6, `bền vững`×1
6. [https://stag.vn/dieu-khoan](https://stag.vn/dieu-khoan) — `vi`, 4,356 tokens, 9 env hits — keywords: `nước`×4, `môi trường`×1, `bền vững`×1, `độc hại`×1, `bảo vệ`×1, `rác`×1
7. [https://stag.vn/khoa-hoc](https://stag.vn/khoa-hoc) — `vi`, 250 tokens, 1 env hits — keywords: `bền vững`×1
8. [https://stag.vn/blog](https://stag.vn/blog) — `vi`, 2,136 tokens, 6 env hits — keywords: `bền vững`×2, `nước`×2, `phát triển bền vững`×1, `môi trường`×1
9. [https://stag.vn/ung-dung-stag-invest](https://stag.vn/ung-dung-stag-invest) — `vi`, 539 tokens, 6 env hits — keywords: `bền vững`×3, `môi trường`×1, `bảo vệ`×1, `nước`×1
10. [https://stag.vn/dau-tu-quy-etf](https://stag.vn/dau-tu-quy-etf) — `vi`, 814 tokens, 4 env hits — keywords: `bền vững`×2, `bảo vệ`×1, `nước`×1
11. [https://stag.vn/dau-tu-quy-mo](https://stag.vn/dau-tu-quy-mo) — `vi`, 669 tokens, 5 env hits — keywords: `bền vững`×3, `nước`×2
12. [https://stag.vn/etfs](https://stag.vn/etfs) — `vi`, 396 tokens, 1 env hits — keywords: `bảo vệ`×1
13. [https://stag.vn/funds](https://stag.vn/funds) — `vi`, 458 tokens, 1 env hits — keywords: `bền vững`×1
14. [https://stag.vn/fund-managers](https://stag.vn/fund-managers) — `vi`, 191 tokens, 0 env hits
15. [https://stag.vn/stocks](https://stag.vn/stocks) — `vi`, 831 tokens, 5 env hits — keywords: `phân bón`×2, `nước`×2, `môi trường`×1

## Env-word breakdown (matched, in original language)

- `bền vững` × 35
- `nước` × 17
- `bảo vệ` × 11
- `môi trường` × 7
- `hệ sinh thái` × 2
- `phát triển bền vững` × 2
- `phân bón` × 2
- `độc hại` × 1
- `rác` × 1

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
