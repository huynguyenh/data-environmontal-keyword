# Word Count Report: https://www.generalatlantic.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,193
- **env_word_count:** 75
- **env_orientation_raw:** 1.44%

## Multi-language alternates declared by site

- `en` → [https://generalatlantic.com/](https://generalatlantic.com/)

## Sources cited (pages crawled)

1. [https://generalatlantic.com/](https://generalatlantic.com/) — `en`, 330 tokens, 4 env hits — keywords: `energy`×3, `sustainable`×1
2. [https://generalatlantic.com/sustainable-infrastructure](https://generalatlantic.com/sustainable-infrastructure) — `en`, 162 tokens, 8 env hits — keywords: `sustainable`×6, `energy`×1, `solar`×1
3. [https://generalatlantic.com/investments?type=Sustainable+Infrastructure](https://generalatlantic.com/investments?type=Sustainable+Infrastructure) — `en`, 54 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
4. [https://generalatlantic.com/sustainability](https://generalatlantic.com/sustainability) — `en`, 253 tokens, 9 env hits — keywords: `sustainability`×8, `energy`×1
5. [https://generalatlantic.com/our-team?group=sustainability](https://generalatlantic.com/our-team?group=sustainability) — `en`, 87 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://generalatlantic.com/investments?type=Financial+Services](https://generalatlantic.com/investments?type=Financial+Services) — `en`, 605 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
7. [https://generalatlantic.com/investments?type=Technology](https://generalatlantic.com/investments?type=Technology) — `en`, 564 tokens, 3 env hits — keywords: `sustainable`×2, `energy`×1
8. [https://generalatlantic.com/capital-solutions](https://generalatlantic.com/capital-solutions) — `en`, 234 tokens, 5 env hits — keywords: `climate`×3, `sustainable`×2
9. [https://generalatlantic.com/our-approach](https://generalatlantic.com/our-approach) — `en`, 354 tokens, 4 env hits — keywords: `energy`×2, `sustainable`×1, `sustainability`×1
10. [https://generalatlantic.com/our-team?group=capital-solutions](https://generalatlantic.com/our-team?group=capital-solutions) — `en`, 491 tokens, 1 env hits — keywords: `energy`×1
11. [https://generalatlantic.com/media-article/general-atlantic-current-portfolio-companies-named-to-fast-companys-2026-worlds-most-innovative-companies-list](https://generalatlantic.com/media-article/general-atlantic-current-portfolio-companies-named-to-fast-companys-2026-worlds-most-innovative-companies-list) — `en`, 176 tokens, 0 env hits
12. [https://generalatlantic.com/value-creation](https://generalatlantic.com/value-creation) — `en`, 310 tokens, 5 env hits — keywords: `sustainability`×3, `sustainable`×1, `climate`×1
13. [https://generalatlantic.com/media-article/general-atlantics-beyondnetzero-publishes-its-annual-climate-and-sustainability-report](https://generalatlantic.com/media-article/general-atlantics-beyondnetzero-publishes-its-annual-climate-and-sustainability-report) — `en`, 118 tokens, 7 env hits — keywords: `climate`×3, `sustainability`×3, `sustainable`×1
14. [https://generalatlantic.com/sitemap_index.xml](https://generalatlantic.com/sitemap_index.xml) — `?`, 0 tokens, 0 env hits
15. [https://generalatlantic.com/our-team?group=investment-team](https://generalatlantic.com/our-team?group=investment-team) — `en`, 1,455 tokens, 24 env hits — keywords: `energy`×22, `sustainable`×2

## Env-word breakdown (matched, in original language)

- `energy` × 33
- `sustainable` × 18
- `sustainability` × 16
- `climate` × 7
- `solar` × 1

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
