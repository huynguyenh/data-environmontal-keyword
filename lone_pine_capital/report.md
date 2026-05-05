# Word Count Report: https://www.lonepinecapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,781
- **env_word_count:** 24
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://lonepinecapital.com/](https://lonepinecapital.com/)

## Sources cited (pages crawled)

1. [https://lonepinecapital.com/](https://lonepinecapital.com/) — `en`, 338 tokens, 0 env hits
2. [https://lonepinecapital.com/responsible-investment-policy](https://lonepinecapital.com/responsible-investment-policy) — `en`, 2,989 tokens, 23 env hits — keywords: `environmental`×8, `carbon`×2, `water`×2, `climate`×2, `natural`×2, `emissions`×1, `air`×1, `pollution`×1, `energy`×1, `waste`×1, `preservation`×1, `contamination`×1
3. [https://lonepinecapital.com/approach](https://lonepinecapital.com/approach) — `en`, 864 tokens, 1 env hits — keywords: `environment`×1
4. [https://lonepinecapital.com/team](https://lonepinecapital.com/team) — `en`, 543 tokens, 0 env hits
5. [https://lonepinecapital.com/story](https://lonepinecapital.com/story) — `en`, 674 tokens, 0 env hits
6. [https://lonepinecapital.com/news](https://lonepinecapital.com/news) — `en`, 784 tokens, 0 env hits
7. [https://lonepinecapital.com/content-type/general-news](https://lonepinecapital.com/content-type/general-news) — `en`, 115 tokens, 0 env hits
8. [https://lonepinecapital.com/content-type/other-media](https://lonepinecapital.com/content-type/other-media) — `en`, 183 tokens, 0 env hits
9. [https://lonepinecapital.com/content-type/podcasts](https://lonepinecapital.com/content-type/podcasts) — `en`, 238 tokens, 0 env hits
10. [https://lonepinecapital.com/gabby-mihalov-50-leading-women-in-hedge-funds-2025](https://lonepinecapital.com/gabby-mihalov-50-leading-women-in-hedge-funds-2025) — `en`, 507 tokens, 0 env hits
11. [https://lonepinecapital.com/kelly-granat-at-bloomberg-invest](https://lonepinecapital.com/kelly-granat-at-bloomberg-invest) — `en`, 503 tokens, 0 env hits
12. [https://lonepinecapital.com/global-conference-2023-speaker-kelly-granat](https://lonepinecapital.com/global-conference-2023-speaker-kelly-granat) — `en`, 502 tokens, 0 env hits
13. [https://lonepinecapital.com/global-conference-2023-speaker-david-craver](https://lonepinecapital.com/global-conference-2023-speaker-david-craver) — `en`, 502 tokens, 0 env hits
14. [https://lonepinecapital.com/fundamentals-still-matter-lone-pines-david-craver](https://lonepinecapital.com/fundamentals-still-matter-lone-pines-david-craver) — `en`, 531 tokens, 0 env hits
15. [https://lonepinecapital.com/steve-mandels-joys-of-compounding-episode](https://lonepinecapital.com/steve-mandels-joys-of-compounding-episode) — `en`, 508 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 8
- `carbon` × 2
- `water` × 2
- `climate` × 2
- `natural` × 2
- `emissions` × 1
- `air` × 1
- `pollution` × 1
- `energy` × 1
- `waste` × 1
- `preservation` × 1
- `contamination` × 1
- `environment` × 1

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
