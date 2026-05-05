# Word Count Report: https://www.octavecapital.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,129
- **env_word_count:** 80
- **env_orientation_raw:** 1.31%

## Multi-language alternates declared by site

- `en` → [https://octavecapital.co/](https://octavecapital.co/)

## Sources cited (pages crawled)

1. [https://octavecapital.co/](https://octavecapital.co/) — `en`, 246 tokens, 4 env hits — keywords: `environmental`×2, `sustainable`×2
2. [https://octavecapital.co/impact](https://octavecapital.co/impact) — `en`, 424 tokens, 7 env hits — keywords: `sustainable`×4, `environmental`×1, `environment`×1, `waste`×1
3. [https://octavecapital.co/our-news/heritas-capital-rebrands-as-octave-capital-investing-for-regeneration-inclusion-and-transformative-impact-outcomes](https://octavecapital.co/our-news/heritas-capital-rebrands-as-octave-capital-investing-for-regeneration-inclusion-and-transformative-impact-outcomes) — `en`, 255 tokens, 1 env hits — keywords: `environmental`×1
4. [https://octavecapital.co/our-news/publishing-our-2024-annual-impact-report](https://octavecapital.co/our-news/publishing-our-2024-annual-impact-report) — `en`, 230 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://octavecapital.co/about](https://octavecapital.co/about) — `en`, 622 tokens, 9 env hits — keywords: `sustainable`×3, `environmental`×2, `energy`×2, `climate`×1, `environment`×1
6. [https://octavecapital.co/portfolio](https://octavecapital.co/portfolio) — `en`, 27 tokens, 0 env hits
7. [https://octavecapital.co/our-news/octave-capital-launches-first-us75m-asia-ocean-fund](https://octavecapital.co/our-news/octave-capital-launches-first-us75m-asia-ocean-fund) — `en`, 223 tokens, 0 env hits
8. [https://octavecapital.co/news](https://octavecapital.co/news) — `en`, 94 tokens, 0 env hits
9. [https://octavecapital.co/team](https://octavecapital.co/team) — `en`, 3,226 tokens, 35 env hits — keywords: `sustainable`×13, `sustainability`×9, `climate`×3, `environmental`×3, `energy`×3, `natural`×2, `carbon`×1, `environments`×1
10. [https://octavecapital.co/our-news/octave-capital-leads-us44m-investment-in-bound4blue-wind-assisted-propulsion](https://octavecapital.co/our-news/octave-capital-leads-us44m-investment-in-bound4blue-wind-assisted-propulsion) — `en`, 271 tokens, 7 env hits — keywords: `emissions`×2, `carbon`×2, `sustainable`×1, `environment`×1, `climate`×1
11. [https://octavecapital.co/our-news/octave-capital-backs-varaha-series-b-fundraise](https://octavecapital.co/our-news/octave-capital-backs-varaha-series-b-fundraise) — `en`, 265 tokens, 12 env hits — keywords: `carbon`×4, `climate`×2, `emissions`×2, `sustainable`×1, `fertilizer`×1, `environmental`×1, `sustainability`×1
12. [https://octavecapital.co/author/octave_capital_admin](https://octavecapital.co/author/octave_capital_admin) — `en`, 246 tokens, 4 env hits — keywords: `environmental`×2, `sustainable`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 27
- `environmental` × 12
- `sustainability` × 10
- `climate` × 7
- `carbon` × 7
- `energy` × 5
- `emissions` × 4
- `environment` × 3
- `natural` × 2
- `waste` × 1
- `environments` × 1
- `fertilizer` × 1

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
