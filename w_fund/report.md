# Word Count Report: https://www.wrule.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,817
- **env_word_count:** 23
- **env_orientation_raw:** 0.48%

## Multi-language alternates declared by site

- `en` → [https://wrule.vc/](https://wrule.vc/)

## Sources cited (pages crawled)

1. [https://wrule.vc/](https://wrule.vc/) — `en`, 832 tokens, 8 env hits — keywords: `recycling`×3, `waste`×2, `emissions`×1, `sustainable`×1, `air`×1
2. [https://wrule.vc/about](https://wrule.vc/about) — `en`, 223 tokens, 0 env hits
3. [https://wrule.vc/our-team](https://wrule.vc/our-team) — `en`, 2,142 tokens, 11 env hits — keywords: `energy`×5, `climate`×3, `sustainability`×1, `sustainable`×1, `environmental`×1
4. [https://wrule.vc/portfolio](https://wrule.vc/portfolio) — `en`, 11 tokens, 0 env hits
5. [https://wrule.vc/for-founders](https://wrule.vc/for-founders) — `en`, 410 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1
6. [https://wrule.vc/interested-in-getting-involved](https://wrule.vc/interested-in-getting-involved) — `en`, 13 tokens, 0 env hits
7. [https://wrule.vc/our-portfolio-strategy](https://wrule.vc/our-portfolio-strategy) — `en`, 410 tokens, 2 env hits — keywords: `sustainability`×1, `environmental`×1
8. [https://wrule.vc/our-investment-thesis](https://wrule.vc/our-investment-thesis) — `en`, 385 tokens, 0 env hits
9. [https://wrule.vc/investing-with-us](https://wrule.vc/investing-with-us) — `en`, 120 tokens, 0 env hits
10. [https://wrule.vc/blog](https://wrule.vc/blog) — `en`, 38 tokens, 0 env hits
11. [https://wrule.vc/hello-world](https://wrule.vc/hello-world) — `en`, 66 tokens, 0 env hits
12. [https://wrule.vc/interested-founders](https://wrule.vc/interested-founders) — `en`, 11 tokens, 0 env hits
13. [https://wrule.vc/team](https://wrule.vc/team) — `?`, 0 tokens, 0 env hits
14. [https://wrule.vc/faq](https://wrule.vc/faq) — `en`, 117 tokens, 0 env hits
15. [https://wrule.vc/category/uncategorized](https://wrule.vc/category/uncategorized) — `en`, 39 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `recycling` × 3
- `climate` × 3
- `sustainability` × 3
- `environmental` × 3
- `waste` × 2
- `sustainable` × 2
- `emissions` × 1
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
