# Word Count Report: https://www.rapyd.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, fr, de, es, pt, is, ru, zh, ja, ko (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,181
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://www.rapyd.net/](https://www.rapyd.net/)
- `fr` → [https://www.rapyd.net/fr/](https://www.rapyd.net/fr/)
- `de` → [https://www.rapyd.net/de/](https://www.rapyd.net/de/)
- `es` → [https://www.rapyd.net/es/](https://www.rapyd.net/es/)
- `pt` → [https://www.rapyd.net/pt/](https://www.rapyd.net/pt/)
- `is` → [https://www.rapyd.net/is/](https://www.rapyd.net/is/)
- `ru` → [https://www.rapyd.net/ru/](https://www.rapyd.net/ru/)
- `zh` → [https://www.rapyd.net/zh-hant/](https://www.rapyd.net/zh-hant/)
- `ja` → [https://www.rapyd.net/ja/](https://www.rapyd.net/ja/)
- `ko` → [https://www.rapyd.net/ko/](https://www.rapyd.net/ko/)

## Sources cited (pages crawled)

1. [https://rapyd.net/](https://rapyd.net/) — `en`, 395 tokens, 0 env hits
2. [https://rapyd.net/company/about-rapyd](https://rapyd.net/company/about-rapyd) — `en`, 502 tokens, 0 env hits
3. [https://rapyd.net/editorial-submission-guidelines](https://rapyd.net/editorial-submission-guidelines) — `en`, 117 tokens, 0 env hits
4. [https://rapyd.net/pt-br/company/about-rapyd](https://rapyd.net/pt-br/company/about-rapyd) — `pt`, 552 tokens, 0 env hits
5. [https://rapyd.net/es/company/about-rapyd](https://rapyd.net/es/company/about-rapyd) — `es`, 564 tokens, 0 env hits
6. [https://rapyd.net/company/about-rapyd/glossary-of-payment-terms](https://rapyd.net/company/about-rapyd/glossary-of-payment-terms) — `en`, 1,164 tokens, 0 env hits
7. [https://rapyd.net/resources/videos/eric-rosenthal-talks-with-medici-about-emerging-growth-opportunities-in-latam](https://rapyd.net/resources/videos/eric-rosenthal-talks-with-medici-about-emerging-growth-opportunities-in-latam) — `en`, 116 tokens, 0 env hits
8. [https://rapyd.net/resources/reports/total-economic-impact-of-rapyd](https://rapyd.net/resources/reports/total-economic-impact-of-rapyd) — `en`, 350 tokens, 0 env hits
9. [https://rapyd.net/resources/infographics/the-total-economic-impact-of-the-rapyd-solution-infographic](https://rapyd.net/resources/infographics/the-total-economic-impact-of-the-rapyd-solution-infographic) — `en`, 70 tokens, 0 env hits
10. [https://rapyd.net/solutions/industries](https://rapyd.net/solutions/industries) — `en`, 620 tokens, 0 env hits
11. [https://rapyd.net/products/pricing](https://rapyd.net/products/pricing) — `en`, 585 tokens, 0 env hits
12. [https://rapyd.net/solutions/cross-border-payments-solutions](https://rapyd.net/solutions/cross-border-payments-solutions) — `en`, 486 tokens, 0 env hits
13. [https://rapyd.net/products](https://rapyd.net/products) — `en`, 519 tokens, 0 env hits
14. [https://rapyd.net/solutions/industries/marketplaces](https://rapyd.net/solutions/industries/marketplaces) — `en`, 503 tokens, 0 env hits
15. [https://rapyd.net/company/partners](https://rapyd.net/company/partners) — `en`, 638 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
