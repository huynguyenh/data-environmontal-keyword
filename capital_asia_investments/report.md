# Word Count Report: https://www.caipartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, th, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,067
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://www.caipartners.com/en/](https://www.caipartners.com/en/)
- `th` → [https://www.caipartners.com/th/](https://www.caipartners.com/th/)
- `zh` → [https://www.caipartners.com/zh-hans/](https://www.caipartners.com/zh-hans/)

## Sources cited (pages crawled)

1. [https://caipartners.com/en](https://caipartners.com/en) — `en`, 772 tokens, 0 env hits
2. [https://caipartners.com/en/our-company/about-cai](https://caipartners.com/en/our-company/about-cai) — `en`, 996 tokens, 0 env hits
3. [https://caipartners.com/our-company/about-cai](https://caipartners.com/our-company/about-cai) — `en`, 996 tokens, 0 env hits
4. [https://caipartners.com/th/our-company/about-cai](https://caipartners.com/th/our-company/about-cai) — `th`, 432 tokens, 0 env hits
5. [https://caipartners.com/zh-hans/our-company/about-cai](https://caipartners.com/zh-hans/our-company/about-cai) — `en`, 406 tokens, 0 env hits
6. [https://caipartners.com/th](https://caipartners.com/th) — `en`, 392 tokens, 0 env hits
7. [https://caipartners.com/en/sitemap](https://caipartners.com/en/sitemap) — `en`, 588 tokens, 0 env hits
8. [https://caipartners.com/zh-hans](https://caipartners.com/zh-hans) — `en`, 379 tokens, 0 env hits
9. [https://caipartners.com/](https://caipartners.com/) — `en`, 772 tokens, 0 env hits
10. [https://caipartners.com/investment-focus](https://caipartners.com/investment-focus) — `en`, 956 tokens, 0 env hits
11. [https://caipartners.com/en/investment-focus](https://caipartners.com/en/investment-focus) — `en`, 956 tokens, 0 env hits
12. [https://caipartners.com/en/kevin-ho](https://caipartners.com/en/kevin-ho) — `en`, 582 tokens, 0 env hits
13. [https://caipartners.com/en/hero-banner/slider-01](https://caipartners.com/en/hero-banner/slider-01) — `en`, 611 tokens, 0 env hits
14. [https://caipartners.com/en/hero-banner/slider-02](https://caipartners.com/en/hero-banner/slider-02) — `en`, 620 tokens, 0 env hits
15. [https://caipartners.com/en/hero-banner/slider-03](https://caipartners.com/en/hero-banner/slider-03) — `en`, 609 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
