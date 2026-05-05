# Word Count Report: https://www.aurumventurepartners.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,036
- **env_word_count:** 17
- **env_orientation_raw:** 0.28%

## Multi-language alternates declared by site

- `en` → [https://aurumventurepartners.vc/](https://aurumventurepartners.vc/)

## Sources cited (pages crawled)

1. [https://aurumventurepartners.vc/](https://aurumventurepartners.vc/) — `en`, 731 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×1, `sustainability`×1
2. [https://aurumventurepartners.vc/aboutus](https://aurumventurepartners.vc/aboutus) — `en`, 779 tokens, 1 env hits — keywords: `environment`×1
3. [https://aurumventurepartners.vc/new_aurumvp/index.php/aboutus](https://aurumventurepartners.vc/new_aurumvp/index.php/aboutus) — `?`, 0 tokens, 0 env hits
4. [https://aurumventurepartners.vc/our-approach](https://aurumventurepartners.vc/our-approach) — `en`, 444 tokens, 0 env hits
5. [https://aurumventurepartners.vc/new_aurumvp/index.php/portfolio](https://aurumventurepartners.vc/new_aurumvp/index.php/portfolio) — `?`, 0 tokens, 0 env hits
6. [https://aurumventurepartners.vc/fund](https://aurumventurepartners.vc/fund) — `en`, 190 tokens, 0 env hits
7. [https://aurumventurepartners.vc/fund-ii](https://aurumventurepartners.vc/fund-ii) — `en`, 7 tokens, 0 env hits
8. [https://aurumventurepartners.vc/portfolio](https://aurumventurepartners.vc/portfolio) — `en`, 717 tokens, 7 env hits — keywords: `sustainable`×3, `solar`×2, `energy`×1, `air`×1
9. [https://aurumventurepartners.vc/team](https://aurumventurepartners.vc/team) — `en`, 97 tokens, 0 env hits
10. [https://aurumventurepartners.vc/news](https://aurumventurepartners.vc/news) — `en`, 517 tokens, 0 env hits
11. [https://aurumventurepartners.vc/events](https://aurumventurepartners.vc/events) — `en`, 423 tokens, 0 env hits
12. [https://aurumventurepartners.vc/home](https://aurumventurepartners.vc/home) — `en`, 654 tokens, 4 env hits — keywords: `sustainable`×2, `environment`×1, `sustainability`×1
13. [https://aurumventurepartners.vc/aurum-ecosystem](https://aurumventurepartners.vc/aurum-ecosystem) — `en`, 401 tokens, 1 env hits — keywords: `environment`×1
14. [https://aurumventurepartners.vc/2023/05/18/blog-post-title-18](https://aurumventurepartners.vc/2023/05/18/blog-post-title-18) — `ca`, 538 tokens, 0 env hits
15. [https://aurumventurepartners.vc/2023/05/18/blog-post-title-17](https://aurumventurepartners.vc/2023/05/18/blog-post-title-17) — `ca`, 538 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `environment` × 4
- `sustainability` × 2
- `solar` × 2
- `energy` × 1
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
