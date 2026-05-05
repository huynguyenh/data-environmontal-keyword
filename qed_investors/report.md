# Word Count Report: https://www.qedinvestors.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,084
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://qedinvestors.com/](https://qedinvestors.com/)

## Sources cited (pages crawled)

1. [https://qedinvestors.com/](https://qedinvestors.com/) — `en`, 2,686 tokens, 0 env hits
2. [https://qedinvestors.com/companies](https://qedinvestors.com/companies) — `en`, 882 tokens, 0 env hits
3. [https://qedinvestors.com/companies/mission-lane](https://qedinvestors.com/companies/mission-lane) — `en`, 166 tokens, 0 env hits
4. [https://qedinvestors.com/companies/nubank](https://qedinvestors.com/companies/nubank) — `en`, 249 tokens, 0 env hits
5. [https://qedinvestors.com/blog](https://qedinvestors.com/blog) — `en`, 180 tokens, 0 env hits
6. [https://qedinvestors.com/resources](https://qedinvestors.com/resources) — `en`, 410 tokens, 0 env hits
7. [https://qedinvestors.com/press-kit](https://qedinvestors.com/press-kit) — `en`, 657 tokens, 0 env hits
8. [https://qedinvestors.com/blog-categories/research](https://qedinvestors.com/blog-categories/research) — `en`, 226 tokens, 0 env hits
9. [https://qedinvestors.com/blog-categories/podcast](https://qedinvestors.com/blog-categories/podcast) — `en`, 241 tokens, 0 env hits
10. [https://qedinvestors.com/companies/credit-karma](https://qedinvestors.com/companies/credit-karma) — `en`, 98 tokens, 0 env hits
11. [https://qedinvestors.com/press-releases](https://qedinvestors.com/press-releases) — `en`, 134 tokens, 0 env hits
12. [https://qedinvestors.com/blog-categories/blog](https://qedinvestors.com/blog-categories/blog) — `en`, 174 tokens, 0 env hits
13. [https://qedinvestors.com/companies/remitly](https://qedinvestors.com/companies/remitly) — `en`, 142 tokens, 0 env hits
14. [https://qedinvestors.com/team](https://qedinvestors.com/team) — `en`, 493 tokens, 0 env hits
15. [https://qedinvestors.com/media-coverage](https://qedinvestors.com/media-coverage) — `en`, 6,346 tokens, 5 env hits — keywords: `environment`×3, `carbon`×2

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `carbon` × 2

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
