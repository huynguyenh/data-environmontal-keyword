# Word Count Report: https://cur8.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,585
- **env_word_count:** 32
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://cur8.capital/](https://cur8.capital/)

## Sources cited (pages crawled)

1. [https://cur8.capital/](https://cur8.capital/) — `en`, 872 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://cur8.capital/about-us/governance-compliance](https://cur8.capital/about-us/governance-compliance) — `en`, 418 tokens, 0 env hits
3. [https://cur8.capital/about-us](https://cur8.capital/about-us) — `en`, 809 tokens, 0 env hits
4. [https://cur8.capital/our-impact](https://cur8.capital/our-impact) — `en`, 346 tokens, 6 env hits — keywords: `environmental`×2, `climate`×2, `sustainable`×1, `energy`×1
5. [https://cur8.capital/geopolitical-headwinds-how-cur8-is-positioned](https://cur8.capital/geopolitical-headwinds-how-cur8-is-positioned) — `en`, 1,590 tokens, 23 env hits — keywords: `energy`×10, `environment`×8, `environments`×1, `erode`×1, `recycled`×1, `natural`×1, `preserving`×1
6. [https://cur8.capital/pharmacy-income](https://cur8.capital/pharmacy-income) — `en`, 339 tokens, 0 env hits
7. [https://cur8.capital/rasmala](https://cur8.capital/rasmala) — `en`, 553 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://cur8.capital/pricing](https://cur8.capital/pricing) — `en`, 534 tokens, 0 env hits
9. [https://cur8.capital/startup](https://cur8.capital/startup) — `en`, 1,192 tokens, 1 env hits — keywords: `climate`×1
10. [https://cur8.capital/references](https://cur8.capital/references) — `en`, 182 tokens, 0 env hits
11. [https://cur8.capital/how-it-works](https://cur8.capital/how-it-works) — `en`, 471 tokens, 0 env hits
12. [https://cur8.capital/why-cur8](https://cur8.capital/why-cur8) — `en`, 809 tokens, 0 env hits
13. [https://cur8.capital/fees](https://cur8.capital/fees) — `en`, 534 tokens, 0 env hits
14. [https://cur8.capital/isa](https://cur8.capital/isa) — `en`, 1,378 tokens, 0 env hits
15. [https://cur8.capital/charities](https://cur8.capital/charities) — `en`, 558 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 11
- `environment` × 8
- `sustainable` × 3
- `climate` × 3
- `environmental` × 2
- `environments` × 1
- `erode` × 1
- `recycled` × 1
- `natural` × 1
- `preserving` × 1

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
