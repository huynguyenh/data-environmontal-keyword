# Word Count Report: https://www.capitalinnovators.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,631
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://capitalinnovators.com/](https://capitalinnovators.com/)

## Sources cited (pages crawled)

1. [https://capitalinnovators.com/](https://capitalinnovators.com/) — `en`, 463 tokens, 0 env hits
2. [https://capitalinnovators.com/about](https://capitalinnovators.com/about) — `en`, 104 tokens, 1 env hits — keywords: `energy`×1
3. [https://capitalinnovators.com/about-ci](https://capitalinnovators.com/about-ci) — `en`, 104 tokens, 1 env hits — keywords: `energy`×1
4. [https://capitalinnovators.com/search](https://capitalinnovators.com/search) — `en`, 49 tokens, 0 env hits
5. [https://capitalinnovators.com/Corporations](https://capitalinnovators.com/Corporations) — `en`, 215 tokens, 0 env hits
6. [https://capitalinnovators.com/angel](https://capitalinnovators.com/angel) — `en`, 212 tokens, 0 env hits
7. [https://capitalinnovators.com/corporate-partnership](https://capitalinnovators.com/corporate-partnership) — `en`, 183 tokens, 0 env hits
8. [https://capitalinnovators.com/venturereadymissouri](https://capitalinnovators.com/venturereadymissouri) — `en`, 222 tokens, 0 env hits
9. [https://capitalinnovators.com/casestudies](https://capitalinnovators.com/casestudies) — `en`, 310 tokens, 1 env hits — keywords: `energy`×1
10. [https://capitalinnovators.com/ventureinvestments](https://capitalinnovators.com/ventureinvestments) — `en`, 117 tokens, 0 env hits
11. [https://capitalinnovators.com/blog](https://capitalinnovators.com/blog) — `en`, 1,317 tokens, 0 env hits
12. [https://capitalinnovators.com/corporate-intrapreneurship](https://capitalinnovators.com/corporate-intrapreneurship) — `en`, 295 tokens, 0 env hits
13. [https://capitalinnovators.com/nga-accelerator-press](https://capitalinnovators.com/nga-accelerator-press) — `en`, 679 tokens, 0 env hits
14. [https://capitalinnovators.com/corporate-offerings](https://capitalinnovators.com/corporate-offerings) — `en`, 215 tokens, 0 env hits
15. [https://capitalinnovators.com/perksandpartners](https://capitalinnovators.com/perksandpartners) — `en`, 146 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 3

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
