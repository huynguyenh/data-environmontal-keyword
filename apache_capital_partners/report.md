# Word Count Report: https://www.apachecapital.co.uk

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,227
- **env_word_count:** 11
- **env_orientation_raw:** 0.26%

## Multi-language alternates declared by site

- `en` → [https://apachecapital.co.uk/](https://apachecapital.co.uk/)

## Sources cited (pages crawled)

1. [https://apachecapital.co.uk/](https://apachecapital.co.uk/) — `en`, 300 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://apachecapital.co.uk/about-us/team](https://apachecapital.co.uk/about-us/team) — `en`, 195 tokens, 0 env hits
3. [https://apachecapital.co.uk/esg](https://apachecapital.co.uk/esg) — `en`, 348 tokens, 7 env hits — keywords: `sustainable`×2, `environmental`×2, `carbon`×2, `environment`×1
4. [https://apachecapital.co.uk/about-us](https://apachecapital.co.uk/about-us) — `en`, 159 tokens, 0 env hits
5. [https://apachecapital.co.uk/apache-capital-appoints-barbora-szabova-as-operations-director-as-it-continues-to-scale-its-rental-living-platform](https://apachecapital.co.uk/apache-capital-appoints-barbora-szabova-as-operations-director-as-it-continues-to-scale-its-rental-living-platform) — `en`, 429 tokens, 0 env hits
6. [https://apachecapital.co.uk/apache-capital-announces-positive-gresb-results-across-its-rental-living-portfolio-and-platform](https://apachecapital.co.uk/apache-capital-announces-positive-gresb-results-across-its-rental-living-portfolio-and-platform) — `en`, 317 tokens, 0 env hits
7. [https://apachecapital.co.uk/present-made-eddington](https://apachecapital.co.uk/present-made-eddington) — `en`, 37 tokens, 0 env hits
8. [https://apachecapital.co.uk/present-made-jv-mill-view](https://apachecapital.co.uk/present-made-jv-mill-view) — `en`, 45 tokens, 0 env hits
9. [https://apachecapital.co.uk/multi-family-housing](https://apachecapital.co.uk/multi-family-housing) — `en`, 412 tokens, 0 env hits
10. [https://apachecapital.co.uk/apache-capitals-landmark-rental-neighbourhood-reaches-practical-completion](https://apachecapital.co.uk/apache-capitals-landmark-rental-neighbourhood-reaches-practical-completion) — `en`, 652 tokens, 2 env hits — keywords: `environment`×2
11. [https://apachecapital.co.uk/news](https://apachecapital.co.uk/news) — `en`, 333 tokens, 0 env hits
12. [https://apachecapital.co.uk/__trashed](https://apachecapital.co.uk/__trashed) — `en`, 179 tokens, 0 env hits
13. [https://apachecapital.co.uk/student-accommodation](https://apachecapital.co.uk/student-accommodation) — `en`, 199 tokens, 0 env hits
14. [https://apachecapital.co.uk/sectors-portfolio](https://apachecapital.co.uk/sectors-portfolio) — `en`, 488 tokens, 1 env hits — keywords: `carbon`×1
15. [https://apachecapital.co.uk/apache-aims-to-raise-up-to-600m-for-second-uk-btr-platform](https://apachecapital.co.uk/apache-aims-to-raise-up-to-600m-for-second-uk-btr-platform) — `en`, 134 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environment` × 3
- `carbon` × 3
- `environmental` × 2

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
