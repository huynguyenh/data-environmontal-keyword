# Word Count Report: https://www.avv.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,773
- **env_word_count:** 31
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://avv.co/](https://avv.co/)
- `vi` → [https://avv.co/vi](https://avv.co/vi)

## Sources cited (pages crawled)

1. [https://avv.co/](https://avv.co/) — `en`, 554 tokens, 0 env hits
2. [https://avv.co/about](https://avv.co/about) — `en`, 413 tokens, 0 env hits
3. [https://avv.co/impact](https://avv.co/impact) — `en`, 419 tokens, 2 env hits — keywords: `environmental`×2
4. [https://avv.co/vi/about](https://avv.co/vi/about) — `vi`, 512 tokens, 4 env hits — keywords: `bền vững`×2, `hệ sinh thái`×1, `môi trường`×1
5. [https://avv.co/vi/impact](https://avv.co/vi/impact) — `en`, 474 tokens, 2 env hits — keywords: `environmental`×2
6. [https://avv.co/vietnam-vc-brief/what-lps-are-missing-about-southeast-asias-funding-downturn](https://avv.co/vietnam-vc-brief/what-lps-are-missing-about-southeast-asias-funding-downturn) — `en`, 1,605 tokens, 3 env hits — keywords: `natural`×2, `environments`×1
7. [https://avv.co/vi/vietnam-vc-brief/what-lps-are-missing-about-southeast-asias-funding-downturn](https://avv.co/vi/vietnam-vc-brief/what-lps-are-missing-about-southeast-asias-funding-downturn) — `en`, 1,660 tokens, 3 env hits — keywords: `natural`×2, `environments`×1
8. [https://avv.co/vietnam-vc-brief/vietnams-digital-technology-law](https://avv.co/vietnam-vc-brief/vietnams-digital-technology-law) — `en`, 969 tokens, 5 env hits — keywords: `climate`×5
9. [https://avv.co/vietnam-vc-brief/vietnams-planned-startup-stock-platform](https://avv.co/vietnam-vc-brief/vietnams-planned-startup-stock-platform) — `en`, 1,127 tokens, 1 env hits — keywords: `recharge`×1
10. [https://avv.co/vietnam-vc-brief/sea-tech-and-startups-in-the-tariff-era](https://avv.co/vietnam-vc-brief/sea-tech-and-startups-in-the-tariff-era) — `en`, 1,323 tokens, 1 env hits — keywords: `energy`×1
11. [https://avv.co/vietnam-vc-brief/a-decade-of-building-together](https://avv.co/vietnam-vc-brief/a-decade-of-building-together) — `en`, 1,364 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://avv.co/connect](https://avv.co/connect) — `en`, 73 tokens, 0 env hits
13. [https://avv.co/portfolio](https://avv.co/portfolio) — `en`, 66 tokens, 0 env hits
14. [https://avv.co/vietnam-vc-brief/how-to-avoid-an-investment-blunder](https://avv.co/vietnam-vc-brief/how-to-avoid-an-investment-blunder) — `en`, 875 tokens, 2 env hits — keywords: `climate`×1, `energy`×1
15. [https://avv.co/vietnam-vc-brief/unleashing-vietnams-private-sector](https://avv.co/vietnam-vc-brief/unleashing-vietnams-private-sector) — `en`, 1,339 tokens, 7 env hits — keywords: `sustainable`×3, `sustainability`×2, `energy`×1, `air`×1

## Env-word breakdown (matched, in original language)

- `climate` × 6
- `environmental` × 4
- `natural` × 4
- `sustainable` × 4
- `energy` × 3
- `bền vững` × 2
- `environments` × 2
- `sustainability` × 2
- `hệ sinh thái` × 1
- `môi trường` × 1
- `recharge` × 1
- `air` × 1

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
