# Word Count Report: https://www.podium.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,456
- **env_word_count:** 4
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://podium.io/](https://podium.io/)

## Sources cited (pages crawled)

1. [https://podium.io/](https://podium.io/) — `en`, 1,231 tokens, 2 env hits — keywords: `waste`×2
2. [https://podium.io/platform/cubs-engine](https://podium.io/platform/cubs-engine) — `en`, 182 tokens, 0 env hits
3. [https://podium.io/solutions/win-more-deals](https://podium.io/solutions/win-more-deals) — `en`, 318 tokens, 0 env hits
4. [https://podium.io/platform/project-conversion](https://podium.io/platform/project-conversion) — `en`, 385 tokens, 0 env hits
5. [https://podium.io/platform/ai](https://podium.io/platform/ai) — `en`, 177 tokens, 0 env hits
6. [https://podium.io/platform/feasibility](https://podium.io/platform/feasibility) — `en`, 298 tokens, 0 env hits
7. [https://podium.io/solutions/explore-more-options](https://podium.io/solutions/explore-more-options) — `en`, 294 tokens, 0 env hits
8. [https://podium.io/solutions/massing-to-bim](https://podium.io/solutions/massing-to-bim) — `en`, 284 tokens, 1 env hits — keywords: `environment`×1
9. [https://podium.io/platform/connectors](https://podium.io/platform/connectors) — `en`, 171 tokens, 0 env hits
10. [https://podium.io/solutions/industrial](https://podium.io/solutions/industrial) — `en`, 422 tokens, 0 env hits
11. [https://podium.io/solutions/automate-the-busywork](https://podium.io/solutions/automate-the-busywork) — `en`, 298 tokens, 0 env hits
12. [https://podium.io/solutions/residential](https://podium.io/solutions/residential) — `en`, 425 tokens, 0 env hits
13. [https://podium.io/solutions/data-center](https://podium.io/solutions/data-center) — `en`, 417 tokens, 0 env hits
14. [https://podium.io/resources/blog](https://podium.io/resources/blog) — `en`, 297 tokens, 0 env hits
15. [https://podium.io/resources/team](https://podium.io/resources/team) — `en`, 257 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `waste` × 2
- `environment` × 2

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
