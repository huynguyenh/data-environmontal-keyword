# Word Count Report: https://www.blackbird.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,404
- **env_word_count:** 21
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://blackbird.vc/](https://blackbird.vc/)

## Sources cited (pages crawled)

1. [https://blackbird.vc/](https://blackbird.vc/) — `en`, 257 tokens, 0 env hits
2. [https://blackbird.vc/about-blackbird](https://blackbird.vc/about-blackbird) — `en`, 728 tokens, 0 env hits
3. [https://blackbird.vc/home-hub](https://blackbird.vc/home-hub) — `en`, 321 tokens, 0 env hits
4. [https://blackbird.vc/get-investment](https://blackbird.vc/get-investment) — `en`, 2,553 tokens, 1 env hits — keywords: `energy`×1
5. [https://blackbird.vc/portfolio](https://blackbird.vc/portfolio) — `en`, 987 tokens, 4 env hits — keywords: `sustainable`×3, `air`×1
6. [https://blackbird.vc/code-of-conduct](https://blackbird.vc/code-of-conduct) — `en`, 1,058 tokens, 2 env hits — keywords: `environment`×2
7. [https://blackbird.vc/brand-media-kit](https://blackbird.vc/brand-media-kit) — `en`, 546 tokens, 2 env hits — keywords: `energy`×1, `watermelon`×1
8. [https://blackbird.vc/team](https://blackbird.vc/team) — `en`, 1,816 tokens, 2 env hits — keywords: `water`×2
9. [https://blackbird.vc/blog](https://blackbird.vc/blog) — `en`, 5,811 tokens, 8 env hits — keywords: `sustainable`×4, `climate`×2, `energy`×2
10. [https://blackbird.vc/community](https://blackbird.vc/community) — `en`, 471 tokens, 0 env hits
11. [https://blackbird.vc/investors](https://blackbird.vc/investors) — `en`, 750 tokens, 0 env hits
12. [https://blackbird.vc/media-tags/product](https://blackbird.vc/media-tags/product) — `en`, 834 tokens, 0 env hits
13. [https://blackbird.vc/foundry-projects/redtail-technology](https://blackbird.vc/foundry-projects/redtail-technology) — `en`, 285 tokens, 1 env hits — keywords: `energy`×1
14. [https://blackbird.vc/foundry](https://blackbird.vc/foundry) — `en`, 1,632 tokens, 1 env hits — keywords: `energy`×1
15. [https://blackbird.vc/perks](https://blackbird.vc/perks) — `en`, 355 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `energy` × 6
- `environment` × 2
- `water` × 2
- `climate` × 2
- `air` × 1
- `watermelon` × 1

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
