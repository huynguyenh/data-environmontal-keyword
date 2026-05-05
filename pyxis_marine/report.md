# Word Count Report: https://www.thepyxis.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,214
- **env_word_count:** 59
- **env_orientation_raw:** 1.84%

## Multi-language alternates declared by site

- `en` → [https://thepyxis.co/](https://thepyxis.co/)

## Sources cited (pages crawled)

1. [https://thepyxis.co/](https://thepyxis.co/) — `en`, 134 tokens, 2 env hits — keywords: `solar-assisted`×1, `energy`×1
2. [https://thepyxis.co/about](https://thepyxis.co/about) — `en`, 379 tokens, 9 env hits — keywords: `energy`×4, `waterways`×1, `sustainability`×1, `emissions`×1, `environments`×1, `sustainable`×1
3. [https://thepyxis.co/technology](https://thepyxis.co/technology) — `en`, 301 tokens, 10 env hits — keywords: `water`×5, `energy`×3, `natural`×1, `solar-assisted`×1
4. [https://thepyxis.co/energy](https://thepyxis.co/energy) — `en`, 213 tokens, 4 env hits — keywords: `energy`×2, `environments`×1, `solar-assisted`×1
5. [https://thepyxis.co/electric-vessels/pyxis-one](https://thepyxis.co/electric-vessels/pyxis-one) — `en`, 335 tokens, 7 env hits — keywords: `carbon`×1, `environment`×1, `emissions`×1, `environmental`×1, `sustainability`×1, `waterfront`×1, `energy`×1
6. [https://thepyxis.co/electric-vessels/pyxis-r](https://thepyxis.co/electric-vessels/pyxis-r) — `en`, 343 tokens, 11 env hits — keywords: `solar-assisted`×3, `energy`×3, `solar`×2, `environments`×2, `recharge`×1
7. [https://thepyxis.co/news-insights](https://thepyxis.co/news-insights) — `en`, 268 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×1, `waters`×1
8. [https://thepyxis.co/news-insights/the-case-for-the-catamaran](https://thepyxis.co/news-insights/the-case-for-the-catamaran) — `en`, 954 tokens, 9 env hits — keywords: `energy`×4, `water`×2, `emissions`×1, `waters`×1, `environment`×1
9. [https://thepyxis.co/electra](https://thepyxis.co/electra) — `en`, 287 tokens, 3 env hits — keywords: `energy`×2, `solar-assisted`×1

## Env-word breakdown (matched, in original language)

- `energy` × 22
- `solar-assisted` × 7
- `water` × 7
- `environments` × 4
- `emissions` × 3
- `sustainability` × 2
- `sustainable` × 2
- `environment` × 2
- `solar` × 2
- `waters` × 2
- `waterways` × 1
- `natural` × 1
- `carbon` × 1
- `environmental` × 1
- `waterfront` × 1
- `recharge` × 1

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
