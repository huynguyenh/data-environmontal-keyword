# Word Count Report: https://www.drivelah.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 19,702
- **env_word_count:** 7
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://drivelah.sg/](https://drivelah.sg/)

## Sources cited (pages crawled)

1. [https://drivelah.sg/](https://drivelah.sg/) — `en`, 1,704 tokens, 0 env hits
2. [https://drivelah.sg/about](https://drivelah.sg/about) — `en`, 587 tokens, 3 env hits — keywords: `environment`×2, `waste`×1
3. [https://drivelah.sg/l/nissan-suv-malaysia-vep-ready-qashqai/69908c1b-2b09-4d30-9155-4ef827b76038](https://drivelah.sg/l/nissan-suv-malaysia-vep-ready-qashqai/69908c1b-2b09-4d30-9155-4ef827b76038) — `en`, 2,938 tokens, 1 env hits — keywords: `natural`×1
4. [https://drivelah.sg/go](https://drivelah.sg/go) — `en`, 489 tokens, 0 env hits
5. [https://drivelah.sg/pricing-comparison-drive-lah-vs-competitors](https://drivelah.sg/pricing-comparison-drive-lah-vs-competitors) — `en`, 506 tokens, 0 env hits
6. [https://drivelah.sg/trust-and-safety](https://drivelah.sg/trust-and-safety) — `en`, 674 tokens, 0 env hits
7. [https://drivelah.sg/l/nissan-qashqai-malaysia-vep-ready/69a00d0f-d0f9-45c5-981c-9261092dfd22](https://drivelah.sg/l/nissan-qashqai-malaysia-vep-ready/69a00d0f-d0f9-45c5-981c-9261092dfd22) — `en`, 2,869 tokens, 1 env hits — keywords: `natural`×1
8. [https://drivelah.sg/rental-agreement](https://drivelah.sg/rental-agreement) — `en`, 2,366 tokens, 1 env hits — keywords: `natural`×1
9. [https://drivelah.sg/drive-lah-gojek-host-your-car](https://drivelah.sg/drive-lah-gojek-host-your-car) — `en`, 682 tokens, 0 env hits
10. [https://drivelah.sg/u](https://drivelah.sg/u) — `en`, 1,704 tokens, 0 env hits
11. [https://drivelah.sg/l/mazda-7seater-malaysia-allowed/698ee4aa-5df3-4d92-8b12-f54994f7b069](https://drivelah.sg/l/mazda-7seater-malaysia-allowed/698ee4aa-5df3-4d92-8b12-f54994f7b069) — `en`, 2,767 tokens, 1 env hits — keywords: `natural`×1
12. [https://drivelah.sg/become-a-host](https://drivelah.sg/become-a-host) — `en`, 1,538 tokens, 0 env hits
13. [https://drivelah.sg/s?/s?address=Singapore&bounds=1.4708809%2C104.04157989999999%2C1.216611%2C103.60650989999999&dates=2026-05-06%2C2026-05-07&hours=09%3A00%2C09%3A00](https://drivelah.sg/s?/s?address=Singapore&bounds=1.4708809%2C104.04157989999999%2C1.216611%2C103.60650989999999&dates=2026-05-06%2C2026-05-07&hours=09%3A00%2C09%3A00) — `en`, 139 tokens, 0 env hits
14. [https://drivelah.sg/blog](https://drivelah.sg/blog) — `?`, 0 tokens, 0 env hits
15. [https://drivelah.sg/rent-a-phv](https://drivelah.sg/rent-a-phv) — `en`, 739 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 4
- `environment` × 2
- `waste` × 1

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
