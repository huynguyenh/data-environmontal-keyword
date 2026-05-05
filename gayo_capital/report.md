# Word Count Report: https://www.gayo.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,229
- **env_word_count:** 65
- **env_orientation_raw:** 1.54%

## Multi-language alternates declared by site

- `en` → [https://gayo.capital/](https://gayo.capital/)

## Sources cited (pages crawled)

1. [https://gayo.capital/](https://gayo.capital/) — `en`, 203 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
2. [https://gayo.capital/about](https://gayo.capital/about) — `en`, 195 tokens, 4 env hits — keywords: `sustainable`×3, `waste`×1
3. [https://gayo.capital/approach](https://gayo.capital/approach) — `en`, 307 tokens, 10 env hits — keywords: `sustainable`×6, `energy`×2, `climate`×2
4. [https://gayo.capital/team](https://gayo.capital/team) — `en`, 41 tokens, 0 env hits
5. [https://gayo.capital/alatte-beauty-com](https://gayo.capital/alatte-beauty-com) — `en`, 529 tokens, 3 env hits — keywords: `natural`×3
6. [https://gayo.capital/pasarmikro-id](https://gayo.capital/pasarmikro-id) — `en`, 343 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
7. [https://gayo.capital/foom](https://gayo.capital/foom) — `en`, 521 tokens, 0 env hits
8. [https://gayo.capital/pkl](https://gayo.capital/pkl) — `en`, 178 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://gayo.capital/wlabku](https://gayo.capital/wlabku) — `en`, 170 tokens, 3 env hits — keywords: `recycling`×1, `waste`×1, `energy`×1
10. [https://gayo.capital/sdg](https://gayo.capital/sdg) — `en`, 281 tokens, 8 env hits — keywords: `waste`×4, `sustainable`×2, `energy`×1, `recycling`×1
11. [https://gayo.capital/pangea](https://gayo.capital/pangea) — `en`, 455 tokens, 18 env hits — keywords: `sustainable`×5, `waste`×4, `sustainability`×3, `recycled`×2, `environmental`×2, `pollution`×1, `water`×1
12. [https://gayo.capital/ocktolife](https://gayo.capital/ocktolife) — `en`, 402 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
13. [https://gayo.capital/investree](https://gayo.capital/investree) — `en`, 433 tokens, 5 env hits — keywords: `environment`×2, `recycling`×1, `waste`×1, `energy`×1
14. [https://gayo.capital/horology-story](https://gayo.capital/horology-story) — `en`, 85 tokens, 0 env hits
15. [https://gayo.capital/sermorpheus](https://gayo.capital/sermorpheus) — `en`, 86 tokens, 4 env hits — keywords: `waste`×1, `sustainable`×1, `environment`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 22
- `waste` × 12
- `environment` × 6
- `sustainability` × 5
- `energy` × 5
- `natural` × 4
- `recycling` × 3
- `climate` × 2
- `recycled` × 2
- `environmental` × 2
- `pollution` × 1
- `water` × 1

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
