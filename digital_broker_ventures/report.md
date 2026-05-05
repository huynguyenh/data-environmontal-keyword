# Word Count Report: https://www.dbventures.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,726
- **env_word_count:** 17
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://dbventures.io/](https://dbventures.io/)

## Sources cited (pages crawled)

1. [https://dbventures.io/](https://dbventures.io/) — `en`, 1,038 tokens, 9 env hits — keywords: `waste`×5, `energy`×1, `sustainable`×1, `recycling`×1, `natural`×1
2. [https://dbventures.io/about](https://dbventures.io/about) — `en`, 809 tokens, 2 env hits — keywords: `natural`×1, `preserving`×1
3. [https://dbventures.io/team](https://dbventures.io/team) — `en`, 363 tokens, 0 env hits
4. [https://dbventures.io/cdn-cgi/l/email-protection](https://dbventures.io/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://dbventures.io/portfolio](https://dbventures.io/portfolio) — `en`, 167 tokens, 0 env hits
6. [https://dbventures.io/news](https://dbventures.io/news) — `en`, 277 tokens, 1 env hits — keywords: `water`×1
7. [https://dbventures.io/portfolio-item/fazwaz-group](https://dbventures.io/portfolio-item/fazwaz-group) — `en`, 455 tokens, 0 env hits
8. [https://dbventures.io/portfolio-item/boatcrowd](https://dbventures.io/portfolio-item/boatcrowd) — `en`, 184 tokens, 0 env hits
9. [https://dbventures.io/portfolio-item/mymeditravel](https://dbventures.io/portfolio-item/mymeditravel) — `en`, 236 tokens, 0 env hits
10. [https://dbventures.io/portfolio-item/thaiger-media](https://dbventures.io/portfolio-item/thaiger-media) — `en`, 196 tokens, 0 env hits
11. [https://dbventures.io/portfolio/boatcrowd](https://dbventures.io/portfolio/boatcrowd) — `en`, 184 tokens, 0 env hits
12. [https://dbventures.io/portfolio/fazwaz-group](https://dbventures.io/portfolio/fazwaz-group) — `en`, 455 tokens, 0 env hits
13. [https://dbventures.io/portfolio/re-marketing](https://dbventures.io/portfolio/re-marketing) — `en`, 119 tokens, 1 env hits — keywords: `natural`×1
14. [https://dbventures.io/portfolio/jobcute](https://dbventures.io/portfolio/jobcute) — `en`, 102 tokens, 0 env hits
15. [https://dbventures.io/portfolio/wayst](https://dbventures.io/portfolio/wayst) — `en`, 141 tokens, 4 env hits — keywords: `recycling`×2, `environmentally-friendly`×1, `waste`×1

## Env-word breakdown (matched, in original language)

- `waste` × 6
- `recycling` × 3
- `natural` × 3
- `energy` × 1
- `sustainable` × 1
- `preserving` × 1
- `water` × 1
- `environmentally-friendly` × 1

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
