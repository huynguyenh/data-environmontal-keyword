# Word Count Report: https://www.mantisvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 9,797
- **env_word_count:** 28
- **env_orientation_raw:** 0.29%

## Sources cited (pages crawled)

1. [https://mantisvc.com/](https://mantisvc.com/) — `en`, 1,078 tokens, 6 env hits — keywords: `environment`×3, `energy`×1, `waste`×1, `sustainable`×1
2. [https://mantisvc.com/about](https://mantisvc.com/about) — `en`, 3,238 tokens, 3 env hits — keywords: `environment`×1, `air`×1, `energy`×1
3. [https://mantisvc.com/portfolio](https://mantisvc.com/portfolio) — `en`, 2,375 tokens, 10 env hits — keywords: `environment`×3, `energy`×3, `natural`×2, `waste`×1, `sustainable`×1
4. [https://mantisvc.com/portfolio-categories/esg](https://mantisvc.com/portfolio-categories/esg) — `en`, 149 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1
5. [https://mantisvc.com/team](https://mantisvc.com/team) — `en`, 158 tokens, 0 env hits
6. [https://mantisvc.com/portfolio-categories/ai-ml](https://mantisvc.com/portfolio-categories/ai-ml) — `en`, 319 tokens, 2 env hits — keywords: `environment`×2
7. [https://mantisvc.com/portfolio-categories/enterprise](https://mantisvc.com/portfolio-categories/enterprise) — `en`, 244 tokens, 0 env hits
8. [https://mantisvc.com/portfolio-categories/frontier](https://mantisvc.com/portfolio-categories/frontier) — `en`, 245 tokens, 3 env hits — keywords: `energy`×3
9. [https://mantisvc.com/portfolio-categories/healthcare](https://mantisvc.com/portfolio-categories/healthcare) — `en`, 294 tokens, 0 env hits
10. [https://mantisvc.com/portfolio-categories/cybersecurity](https://mantisvc.com/portfolio-categories/cybersecurity) — `en`, 281 tokens, 0 env hits
11. [https://mantisvc.com/portfolio-categories/gaming](https://mantisvc.com/portfolio-categories/gaming) — `en`, 231 tokens, 0 env hits
12. [https://mantisvc.com/portfolio-categories/fintech](https://mantisvc.com/portfolio-categories/fintech) — `en`, 461 tokens, 0 env hits
13. [https://mantisvc.com/portfolio-categories/logistics](https://mantisvc.com/portfolio-categories/logistics) — `en`, 172 tokens, 0 env hits
14. [https://mantisvc.com/portfolio-categories/consumer](https://mantisvc.com/portfolio-categories/consumer) — `en`, 291 tokens, 1 env hits — keywords: `natural`×1
15. [https://mantisvc.com/portfolio-categories/e-commerce](https://mantisvc.com/portfolio-categories/e-commerce) — `en`, 261 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `energy` × 8
- `waste` × 3
- `sustainable` × 3
- `natural` × 3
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
