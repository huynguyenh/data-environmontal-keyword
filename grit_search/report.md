# Word Count Report: https://www.gritsearch.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,915
- **env_word_count:** 11
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://gritsearch.com/](https://gritsearch.com/)

## Sources cited (pages crawled)

1. [https://gritsearch.com/](https://gritsearch.com/) — `en`, 836 tokens, 0 env hits
2. [https://gritsearch.com/employment-insights/resources-employment-insights/complete-guide-sustainable-recruitment-strategy](https://gritsearch.com/employment-insights/resources-employment-insights/complete-guide-sustainable-recruitment-strategy) — `en`, 579 tokens, 7 env hits — keywords: `sustainable`×6, `environment`×1
3. [https://gritsearch.com/employment-insights/attracting-candidates/pandemic-rebound-part-3-long-term-impacts-newest-trends-we-can-expect](https://gritsearch.com/employment-insights/attracting-candidates/pandemic-rebound-part-3-long-term-impacts-newest-trends-we-can-expect) — `en`, 2,550 tokens, 3 env hits — keywords: `environment`×3
4. [https://gritsearch.com/employment-insights/workplace-management/tips-to-defining-your-team-roles-and-responsibilities](https://gritsearch.com/employment-insights/workplace-management/tips-to-defining-your-team-roles-and-responsibilities) — `en`, 1,503 tokens, 0 env hits
5. [https://gritsearch.com/about](https://gritsearch.com/about) — `en`, 568 tokens, 0 env hits
6. [https://gritsearch.com/hiring-solutions](https://gritsearch.com/hiring-solutions) — `en`, 306 tokens, 0 env hits
7. [https://gritsearch.com/grit-talent-platform](https://gritsearch.com/grit-talent-platform) — `en`, 936 tokens, 0 env hits
8. [https://gritsearch.com/hiring-insights](https://gritsearch.com/hiring-insights) — `en`, 571 tokens, 1 env hits — keywords: `environment`×1
9. [https://gritsearch.com/hiring-methodology](https://gritsearch.com/hiring-methodology) — `en`, 374 tokens, 0 env hits
10. [https://gritsearch.com/press](https://gritsearch.com/press) — `en`, 434 tokens, 0 env hits
11. [https://gritsearch.com/hiring](https://gritsearch.com/hiring) — `en`, 132 tokens, 0 env hits
12. [https://gritsearch.com/partnerships](https://gritsearch.com/partnerships) — `en`, 299 tokens, 0 env hits
13. [https://gritsearch.com/join-us](https://gritsearch.com/join-us) — `en`, 594 tokens, 0 env hits
14. [https://gritsearch.com/page/2](https://gritsearch.com/page/2) — `en`, 836 tokens, 0 env hits
15. [https://gritsearch.com/blog-hiring-insight-hiring-process](https://gritsearch.com/blog-hiring-insight-hiring-process) — `en`, 397 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `environment` × 5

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
