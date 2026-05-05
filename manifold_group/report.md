# Word Count Report: https://www.manifold.group

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,021
- **env_word_count:** 24
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://manifold.group/](https://manifold.group/)

## Sources cited (pages crawled)

1. [https://manifold.group/](https://manifold.group/) — `en`, 645 tokens, 2 env hits — keywords: `environments`×1, `sustainability`×1
2. [https://manifold.group/about](https://manifold.group/about) — `en`, 497 tokens, 0 env hits
3. [https://manifold.group/services/health-tech-enablement](https://manifold.group/services/health-tech-enablement) — `en`, 762 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
4. [https://manifold.group/services/tech-enablement](https://manifold.group/services/tech-enablement) — `en`, 587 tokens, 2 env hits — keywords: `sustainable`×2
5. [https://manifold.group/industries/healthcare](https://manifold.group/industries/healthcare) — `en`, 822 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://manifold.group/industries/industrials-and-manufacturing](https://manifold.group/industries/industrials-and-manufacturing) — `en`, 659 tokens, 10 env hits — keywords: `sustainability`×3, `sustainable`×3, `energy`×2, `waste`×2
7. [https://manifold.group/services/data-and-ai](https://manifold.group/services/data-and-ai) — `en`, 1,068 tokens, 1 env hits — keywords: `environment`×1
8. [https://manifold.group/industries/professional-services](https://manifold.group/industries/professional-services) — `en`, 587 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://manifold.group/services/app-dev](https://manifold.group/services/app-dev) — `en`, 864 tokens, 0 env hits
10. [https://manifold.group/services/services](https://manifold.group/services/services) — `en`, 171 tokens, 0 env hits
11. [https://manifold.group/insights](https://manifold.group/insights) — `en`, 465 tokens, 0 env hits
12. [https://manifold.group/partners/oracle-health](https://manifold.group/partners/oracle-health) — `en`, 841 tokens, 1 env hits — keywords: `environment`×1
13. [https://manifold.group/partners/microsoft](https://manifold.group/partners/microsoft) — `en`, 912 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
14. [https://manifold.group/partners/partners](https://manifold.group/partners/partners) — `en`, 151 tokens, 0 env hits
15. [https://manifold.group/workflow-automation](https://manifold.group/workflow-automation) — `en`, 990 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `sustainability` × 5
- `environment` × 3
- `environments` × 2
- `energy` × 2
- `waste` × 2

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
