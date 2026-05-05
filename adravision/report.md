# Word Count Report: https://www.adra.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,870
- **env_word_count:** 3
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://www.adra.ai/](https://www.adra.ai/)

## Sources cited (pages crawled)

1. [https://adra.ai/](https://adra.ai/) — `en`, 95 tokens, 0 env hits
2. [https://adra.ai/about](https://adra.ai/about) — `en`, 59 tokens, 0 env hits
3. [https://adra.ai/for-dsos](https://adra.ai/for-dsos) — `en`, 56 tokens, 0 env hits
4. [https://adra.ai/for-insurers](https://adra.ai/for-insurers) — `en`, 39 tokens, 0 env hits
5. [https://adra.ai/compliance](https://adra.ai/compliance) — `en`, 127 tokens, 0 env hits
6. [https://adra.ai/blank](https://adra.ai/blank) — `en`, 47 tokens, 0 env hits
7. [https://adra.ai/blog](https://adra.ai/blog) — `en`, 172 tokens, 0 env hits
8. [https://adra.ai/post/adravision-partners-with-fluent-to-enhance-ai-powered-oral-health-platform](https://adra.ai/post/adravision-partners-with-fluent-to-enhance-ai-powered-oral-health-platform) — `en`, 312 tokens, 0 env hits
9. [https://adra.ai/post/adravision-5handed-cleared-by-health-singapore-authority-in-april-2024](https://adra.ai/post/adravision-5handed-cleared-by-health-singapore-authority-in-april-2024) — `en`, 263 tokens, 0 env hits
10. [https://adra.ai/post/comparative-evaluation-of-adravision-5handed-and-endodontists-in-detecting-periapical-lesions-on-den](https://adra.ai/post/comparative-evaluation-of-adravision-5handed-and-endodontists-in-detecting-periapical-lesions-on-den) — `en`, 45 tokens, 0 env hits
11. [https://adra.ai/post/adravision-featured-in-the-dental-surgeon-magazine](https://adra.ai/post/adravision-featured-in-the-dental-surgeon-magazine) — `en`, 161 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://adra.ai/post/adravision-receives-food-and-drug-administration-clearance-for-its-adravision-perio-device](https://adra.ai/post/adravision-receives-food-and-drug-administration-clearance-for-its-adravision-perio-device) — `en`, 328 tokens, 0 env hits
13. [https://adra.ai/post/3-superpowers-of-ai-in-dentistry](https://adra.ai/post/3-superpowers-of-ai-in-dentistry) — `en`, 583 tokens, 1 env hits — keywords: `natural`×1
14. [https://adra.ai/post/why-ai-driven-vetting-of-dental-insurance-claims-benefits-everyone](https://adra.ai/post/why-ai-driven-vetting-of-dental-insurance-claims-benefits-everyone) — `en`, 377 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://adra.ai/patients](https://adra.ai/patients) — `en`, 206 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `natural` × 1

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
