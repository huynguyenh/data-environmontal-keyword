# Word Count Report: https://www.basisset.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,858
- **env_word_count:** 11
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://basisset.com/](https://basisset.com/)

## Sources cited (pages crawled)

1. [https://basisset.com/](https://basisset.com/) — `en`, 3,067 tokens, 0 env hits
2. [https://basisset.com/portfolio-companies/quince](https://basisset.com/portfolio-companies/quince) — `en`, 100 tokens, 0 env hits
3. [https://basisset.com/basis-set-ai-fellowship](https://basisset.com/basis-set-ai-fellowship) — `en`, 588 tokens, 0 env hits
4. [https://basisset.com/portfolio-companies/cusp](https://basisset.com/portfolio-companies/cusp) — `en`, 108 tokens, 2 env hits — keywords: `carbon`×1, `energy`×1
5. [https://basisset.com/team-members/jennifer-lee](https://basisset.com/team-members/jennifer-lee) — `en`, 195 tokens, 0 env hits
6. [https://basisset.com/portfolio-companies/openart](https://basisset.com/portfolio-companies/openart) — `en`, 132 tokens, 0 env hits
7. [https://basisset.com/portfolio-companies/simular](https://basisset.com/portfolio-companies/simular) — `en`, 107 tokens, 0 env hits
8. [https://basisset.com/portfolio-companies/path](https://basisset.com/portfolio-companies/path) — `en`, 122 tokens, 0 env hits
9. [https://basisset.com/team-members/rachel-wong](https://basisset.com/team-members/rachel-wong) — `en`, 271 tokens, 2 env hits — keywords: `water`×2
10. [https://basisset.com/basis-set-faq](https://basisset.com/basis-set-faq) — `en`, 5,394 tokens, 7 env hits — keywords: `water`×2, `climate`×1, `air`×1, `environments`×1, `natural`×1, `waterfalls`×1
11. [https://basisset.com/?28a0cde4_page=2](https://basisset.com/?28a0cde4_page=2) — `en`, 3,067 tokens, 0 env hits
12. [https://basisset.com/?92f1ac7a_page=2](https://basisset.com/?92f1ac7a_page=2) — `en`, 3,036 tokens, 0 env hits
13. [https://basisset.com/team](https://basisset.com/team) — `en`, 209 tokens, 0 env hits
14. [https://basisset.com/the-enterprise-sales-holiday-wish-list](https://basisset.com/the-enterprise-sales-holiday-wish-list) — `?`, 0 tokens, 0 env hits
15. [https://basisset.com/portfolio](https://basisset.com/portfolio) — `en`, 1,462 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 4
- `carbon` × 1
- `energy` × 1
- `climate` × 1
- `air` × 1
- `environments` × 1
- `natural` × 1
- `waterfalls` × 1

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
