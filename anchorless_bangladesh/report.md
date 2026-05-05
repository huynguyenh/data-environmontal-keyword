# Word Count Report: https://www.anchorless.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 2,508
- **env_word_count:** 23
- **env_orientation_raw:** 0.92%

## Sources cited (pages crawled)

1. [https://anchorless.vc/](https://anchorless.vc/) — `en`, 99 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://anchorless.vc/sustainability](https://anchorless.vc/sustainability) — `en`, 306 tokens, 9 env hits — keywords: `sustainability`×4, `environmental`×4, `sustainable`×1
3. [https://anchorless.vc/about](https://anchorless.vc/about) — `?`, 0 tokens, 0 env hits
4. [https://anchorless.vc/portfolio](https://anchorless.vc/portfolio) — `en`, 107 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://anchorless.vc/people](https://anchorless.vc/people) — `en`, 147 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://anchorless.vc/portfolio/agroshift](https://anchorless.vc/portfolio/agroshift) — `en`, 164 tokens, 2 env hits — keywords: `environment`×1, `sustainability`×1
7. [https://anchorless.vc/sustainability-copy](https://anchorless.vc/sustainability-copy) — `?`, 0 tokens, 0 env hits
8. [https://anchorless.vc/portfolio/alice-labs](https://anchorless.vc/portfolio/alice-labs) — `en`, 133 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
9. [https://anchorless.vc/portfolio/hypescout](https://anchorless.vc/portfolio/hypescout) — `en`, 267 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://anchorless.vc/portfolio/loop](https://anchorless.vc/portfolio/loop) — `en`, 167 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://anchorless.vc/portfolio/pathao](https://anchorless.vc/portfolio/pathao) — `en`, 134 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://anchorless.vc/portfolio/shikho](https://anchorless.vc/portfolio/shikho) — `en`, 174 tokens, 1 env hits — keywords: `sustainability`×1
13. [https://anchorless.vc/people/daniyal-baig](https://anchorless.vc/people/daniyal-baig) — `en`, 156 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://anchorless.vc/people/diptha-saha](https://anchorless.vc/people/diptha-saha) — `en`, 337 tokens, 1 env hits — keywords: `sustainability`×1
15. [https://anchorless.vc/people/fahim-ahmed](https://anchorless.vc/people/fahim-ahmed) — `en`, 317 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 16
- `environmental` × 4
- `sustainable` × 2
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
