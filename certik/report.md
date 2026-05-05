# Word Count Report: https://www.certik.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ko, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,959
- **env_word_count:** 23
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://www.certik.com](https://www.certik.com)
- `ko` → [https://www.certik.com/ko](https://www.certik.com/ko)
- `zh` → [https://www.certik.com/zh-CN](https://www.certik.com/zh-CN)

## Sources cited (pages crawled)

1. [https://certik.com/](https://certik.com/) — `en`, 3,769 tokens, 0 env hits
2. [https://certik.com/company/about](https://certik.com/company/about) — `en`, 1,488 tokens, 4 env hits — keywords: `sustainability`×2, `energy`×1, `sustainable`×1
3. [https://certik.com/ko/company/about](https://certik.com/ko/company/about) — `en`, 1,376 tokens, 4 env hits — keywords: `sustainability`×2, `energy`×1, `sustainable`×1
4. [https://certik.com/zh-CN/company/about](https://certik.com/zh-CN/company/about) — `en`, 1,421 tokens, 4 env hits — keywords: `sustainability`×2, `energy`×1, `sustainable`×1
5. [https://certik.com/company/trust-and-security](https://certik.com/company/trust-and-security) — `en`, 298 tokens, 0 env hits
6. [https://certik.com/company/research](https://certik.com/company/research) — `en`, 670 tokens, 1 env hits — keywords: `environments`×1
7. [https://certik.com/products/skynet-score](https://certik.com/products/skynet-score) — `en`, 533 tokens, 0 env hits
8. [https://certik.com/products/skyinsights](https://certik.com/products/skyinsights) — `en`, 467 tokens, 1 env hits — keywords: `environment`×1
9. [https://certik.com/products/skynode](https://certik.com/products/skynode) — `en`, 946 tokens, 0 env hits
10. [https://certik.com/products/dlt-security-solutions](https://certik.com/products/dlt-security-solutions) — `en`, 623 tokens, 5 env hits — keywords: `environments`×5
11. [https://certik.com/company/worker-validation](https://certik.com/company/worker-validation) — `en`, 355 tokens, 0 env hits
12. [https://certik.com/products/kyc](https://certik.com/products/kyc) — `en`, 641 tokens, 0 env hits
13. [https://certik.com/products/pentest](https://certik.com/products/pentest) — `en`, 789 tokens, 3 env hits — keywords: `environments`×3
14. [https://certik.com/products/formal-verification](https://certik.com/products/formal-verification) — `en`, 623 tokens, 1 env hits — keywords: `environment`×1
15. [https://certik.com/products/vara](https://certik.com/products/vara) — `en`, 960 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 9
- `sustainability` × 6
- `energy` × 3
- `sustainable` × 3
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
