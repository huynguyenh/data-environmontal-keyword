# Word Count Report: https://www.nexttech.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,394
- **env_word_count:** 29
- **env_orientation_raw:** 1.21%

## Multi-language alternates declared by site

- `en` → [https://nexttech.asia/](https://nexttech.asia/)

## Sources cited (pages crawled)

1. [https://nexttech.asia/](https://nexttech.asia/) — `en`, 84 tokens, 2 env hits — keywords: `environment`×2
2. [https://nexttech.asia/about/people](https://nexttech.asia/about/people) — `en`, 151 tokens, 2 env hits — keywords: `environment`×2
3. [https://nexttech.asia/about/presence](https://nexttech.asia/about/presence) — `id`, 100 tokens, 2 env hits — keywords: `environment`×2
4. [https://nexttech.asia/about](https://nexttech.asia/about) — `en`, 138 tokens, 2 env hits — keywords: `environment`×2
5. [https://nexttech.asia/about/journey](https://nexttech.asia/about/journey) — `en`, 94 tokens, 2 env hits — keywords: `environment`×2
6. [https://nexttech.asia/people](https://nexttech.asia/people) — `en`, 112 tokens, 3 env hits — keywords: `environment`×3
7. [https://nexttech.asia/portfolios](https://nexttech.asia/portfolios) — `en`, 714 tokens, 2 env hits — keywords: `environment`×2
8. [https://nexttech.asia/portfolios/vimo](https://nexttech.asia/portfolios/vimo) — `en`, 202 tokens, 2 env hits — keywords: `environment`×2
9. [https://nexttech.asia/portfolios/nganluong](https://nexttech.asia/portfolios/nganluong) — `en`, 236 tokens, 2 env hits — keywords: `environment`×2
10. [https://nexttech.asia/people/benefit-care](https://nexttech.asia/people/benefit-care) — `en`, 159 tokens, 2 env hits — keywords: `environment`×2
11. [https://nexttech.asia/people/environment](https://nexttech.asia/people/environment) — `en`, 191 tokens, 6 env hits — keywords: `environment`×6
12. [https://nexttech.asia/people/core-values](https://nexttech.asia/people/core-values) — `en`, 213 tokens, 2 env hits — keywords: `environment`×2

## Env-word breakdown (matched, in original language)

- `environment` × 29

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
