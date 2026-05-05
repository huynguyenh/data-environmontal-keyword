# Word Count Report: https://www.singularitynet.io

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,060
- **env_word_count:** 9
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://singularitynet.io/](https://singularitynet.io/)

## Sources cited (pages crawled)

1. [https://singularitynet.io/](https://singularitynet.io/) — `en`, 506 tokens, 0 env hits
2. [https://singularitynet.io/aboutus](https://singularitynet.io/aboutus) — `en`, 254 tokens, 0 env hits
3. [https://singularitynet.io/debunking-the-most-common-myths-about-artificial-general-intelligence-agi](https://singularitynet.io/debunking-the-most-common-myths-about-artificial-general-intelligence-agi) — `en`, 1,557 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
4. [https://singularitynet.io/accelerationists-vs-decels-doomers-vs-utopians-the-tribalization-of-agi-ethics](https://singularitynet.io/accelerationists-vs-decels-doomers-vs-utopians-the-tribalization-of-agi-ethics) — `en`, 1,678 tokens, 2 env hits — keywords: `climate`×1, `natural`×1
5. [https://singularitynet.io/does-gpt-4-have-a-sense-of-morality-insights-from-the-ethics-dataset-evaluation](https://singularitynet.io/does-gpt-4-have-a-sense-of-morality-insights-from-the-ethics-dataset-evaluation) — `en`, 1,336 tokens, 0 env hits
6. [https://singularitynet.io/products](https://singularitynet.io/products) — `?`, 0 tokens, 0 env hits
7. [https://singularitynet.io/updates/news](https://singularitynet.io/updates/news) — `en`, 250 tokens, 0 env hits
8. [https://singularitynet.io/ecosystem](https://singularitynet.io/ecosystem) — `en`, 488 tokens, 0 env hits
9. [https://singularitynet.io/research-initiatives](https://singularitynet.io/research-initiatives) — `en`, 503 tokens, 0 env hits
10. [https://singularitynet.io/updates/events](https://singularitynet.io/updates/events) — `en`, 419 tokens, 0 env hits
11. [https://singularitynet.io/hyperon-progress-from-prototypes-to-scalable-intelligence](https://singularitynet.io/hyperon-progress-from-prototypes-to-scalable-intelligence) — `en`, 2,053 tokens, 4 env hits — keywords: `environments`×2, `preserving`×1, `environment`×1
12. [https://singularitynet.io/singularitynet-appoints-joe-honan-as-singularity-compute-ceo](https://singularitynet.io/singularitynet-appoints-joe-honan-as-singularity-compute-ceo) — `en`, 793 tokens, 0 env hits
13. [https://singularitynet.io/hyperclaw-a-cognitive-orchestration-layer-for-the-road-to-agi](https://singularitynet.io/hyperclaw-a-cognitive-orchestration-layer-for-the-road-to-agi) — `en`, 1,666 tokens, 1 env hits — keywords: `natural`×1
14. [https://singularitynet.io/search-page](https://singularitynet.io/search-page) — `en`, 68 tokens, 0 env hits
15. [https://singularitynet.io/updates/blogs](https://singularitynet.io/updates/blogs) — `en`, 489 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `natural` × 2
- `environments` × 2
- `energy` × 1
- `climate` × 1
- `preserving` × 1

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
