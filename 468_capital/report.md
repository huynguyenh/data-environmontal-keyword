# Word Count Report: https://468cap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,255
- **env_word_count:** 37
- **env_orientation_raw:** 0.70%

## Multi-language alternates declared by site

- `en` → [https://468cap.com/](https://468cap.com/)

## Sources cited (pages crawled)

1. [https://468cap.com/](https://468cap.com/) — `en`, 192 tokens, 2 env hits — keywords: `energy`×1, `climate`×1
2. [https://468cap.com/about](https://468cap.com/about) — `en`, 252 tokens, 6 env hits — keywords: `energy`×4, `climate`×2
3. [https://468cap.com/imprint](https://468cap.com/imprint) — `de`, 39 tokens, 0 env hits
4. [https://468cap.com/newsroom](https://468cap.com/newsroom) — `en`, 389 tokens, 4 env hits — keywords: `energy`×3, `natural`×1
5. [https://468cap.com/sfdr](https://468cap.com/sfdr) — `?`, 0 tokens, 0 env hits
6. [https://468cap.com/portfolio](https://468cap.com/portfolio) — `en`, 62 tokens, 0 env hits
7. [https://468cap.com/battery-storage-company-terra-one-raises-7-5m-to-power-transition-to-green-energy](https://468cap.com/battery-storage-company-terra-one-raises-7-5m-to-power-transition-to-green-energy) — `en`, 675 tokens, 20 env hits — keywords: `energy`×16, `climate`×2, `solar`×2
8. [https://468cap.com/investors-back-askuis-unique-approach-to-process-automation-with-e4-3m-funding](https://468cap.com/investors-back-askuis-unique-approach-to-process-automation-with-e4-3m-funding) — `en`, 391 tokens, 0 env hits
9. [https://468cap.com/astroforge-raises-40m-series-a](https://468cap.com/astroforge-raises-40m-series-a) — `en`, 127 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://468cap.com/karri-secures-pre-seed-to-launch-smart-walkie-talkie-for-kids-to-communicate-safely-with-parents](https://468cap.com/karri-secures-pre-seed-to-launch-smart-walkie-talkie-for-kids-to-communicate-safely-with-parents) — `en`, 638 tokens, 1 env hits — keywords: `waterproof`×1
11. [https://468cap.com/codesphere-raises-18m-series-a](https://468cap.com/codesphere-raises-18m-series-a) — `en`, 282 tokens, 0 env hits
12. [https://468cap.com/yoneda-labs-raises-4-million-to-build-foundation-model-for-chemists](https://468cap.com/yoneda-labs-raises-4-million-to-build-foundation-model-for-chemists) — `en`, 279 tokens, 1 env hits — keywords: `waste`×1
13. [https://468cap.com/userhub-secures-3-2m-to-help-saas-startups-monetize-and-scale](https://468cap.com/userhub-secures-3-2m-to-help-saas-startups-monetize-and-scale) — `en`, 579 tokens, 1 env hits — keywords: `natural`×1
14. [https://468cap.com/761-2](https://468cap.com/761-2) — `en`, 776 tokens, 0 env hits
15. [https://468cap.com/razor-group-acquires-us-amazon-aggregator-perch-and-announces-series-d-financing-round](https://468cap.com/razor-group-acquires-us-amazon-aggregator-perch-and-announces-series-d-financing-round) — `en`, 574 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `energy` × 24
- `climate` × 5
- `natural` × 2
- `solar` × 2
- `sustainable` × 1
- `waterproof` × 1
- `waste` × 1
- `environment` × 1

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
