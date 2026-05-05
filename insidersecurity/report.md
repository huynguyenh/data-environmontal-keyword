# Word Count Report: https://www.insidersecurity.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,726
- **env_word_count:** 8
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://insidersecurity.co/](https://insidersecurity.co/)

## Sources cited (pages crawled)

1. [https://insidersecurity.co/](https://insidersecurity.co/) — `en`, 386 tokens, 0 env hits
2. [https://insidersecurity.co/service-privacy-policy](https://insidersecurity.co/service-privacy-policy) — `en`, 1,875 tokens, 1 env hits — keywords: `natural`×1
3. [https://insidersecurity.co/products/CSX](https://insidersecurity.co/products/CSX) — `en`, 391 tokens, 0 env hits
4. [https://insidersecurity.co/company](https://insidersecurity.co/company) — `en`, 337 tokens, 0 env hits
5. [https://insidersecurity.co/google-api-services-usage-disclosure](https://insidersecurity.co/google-api-services-usage-disclosure) — `en`, 183 tokens, 0 env hits
6. [https://insidersecurity.co/products/database-activity-monitor](https://insidersecurity.co/products/database-activity-monitor) — `en`, 422 tokens, 1 env hits — keywords: `environment`×1
7. [https://insidersecurity.co/products/cloud-security-monitor](https://insidersecurity.co/products/cloud-security-monitor) — `en`, 572 tokens, 0 env hits
8. [https://insidersecurity.co/products/automated-user-and-entity-behaviour-analytics](https://insidersecurity.co/products/automated-user-and-entity-behaviour-analytics) — `en`, 498 tokens, 0 env hits
9. [https://insidersecurity.co/resources/product-information](https://insidersecurity.co/resources/product-information) — `?`, 0 tokens, 0 env hits
10. [https://insidersecurity.co/Products/CSX](https://insidersecurity.co/Products/CSX) — `en`, 391 tokens, 0 env hits
11. [https://insidersecurity.co/products/csx](https://insidersecurity.co/products/csx) — `en`, 391 tokens, 0 env hits
12. [https://insidersecurity.co/resources/news](https://insidersecurity.co/resources/news) — `?`, 0 tokens, 0 env hits
13. [https://insidersecurity.co/resources](https://insidersecurity.co/resources) — `en`, 795 tokens, 0 env hits
14. [https://insidersecurity.co/certifications](https://insidersecurity.co/certifications) — `en`, 436 tokens, 0 env hits
15. [https://insidersecurity.co/mongobleed-explained](https://insidersecurity.co/mongobleed-explained) — `en`, 1,049 tokens, 6 env hits — keywords: `environments`×6

## Env-word breakdown (matched, in original language)

- `environments` × 6
- `natural` × 1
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
