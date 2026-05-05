# Word Count Report: https://www.hydrax.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,109
- **env_word_count:** 58
- **env_orientation_raw:** 1.41%

## Multi-language alternates declared by site

- `en` → [https://www.hydrax.io/](https://www.hydrax.io/)
- `vi` → [https://www.hydrax.io/vn/](https://www.hydrax.io/vn/)

## Sources cited (pages crawled)

1. [https://hydrax.io/](https://hydrax.io/) — `en`, 485 tokens, 4 env hits — keywords: `carbon`×2, `sustainable`×2
2. [https://hydrax.io/about](https://hydrax.io/about) — `en`, 322 tokens, 3 env hits — keywords: `environment`×1, `carbon`×1, `sustainable`×1
3. [https://hydrax.io/carbon-and-sustainable-finance](https://hydrax.io/carbon-and-sustainable-finance) — `en`, 248 tokens, 13 env hits — keywords: `carbon`×7, `sustainable`×4, `environmentally`×1, `sustainability`×1
4. [https://hydrax.io/vn/about](https://hydrax.io/vn/about) — `vi`, 311 tokens, 3 env hits — keywords: `môi trường`×1, `bền vững`×1, `carbon`×1
5. [https://hydrax.io/vn/carbon-and-sustainable-finance](https://hydrax.io/vn/carbon-and-sustainable-finance) — `vi`, 275 tokens, 13 env hits — keywords: `carbon`×7, `bền vững`×5, `thân thiện với môi trường`×1
6. [https://hydrax.io/services/tokenisation-services](https://hydrax.io/services/tokenisation-services) — `en`, 178 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
7. [https://hydrax.io/technology](https://hydrax.io/technology) — `en`, 438 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
8. [https://hydrax.io/services/digitalsecurities-exchange](https://hydrax.io/services/digitalsecurities-exchange) — `en`, 177 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
9. [https://hydrax.io/enterprise-solutions/rfq-otc](https://hydrax.io/enterprise-solutions/rfq-otc) — `en`, 213 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
10. [https://hydrax.io/services/regulated-brokerdealer](https://hydrax.io/services/regulated-brokerdealer) — `en`, 167 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
11. [https://hydrax.io/services](https://hydrax.io/services) — `en`, 339 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
12. [https://hydrax.io/enterprise-solutions/pricing-engine](https://hydrax.io/enterprise-solutions/pricing-engine) — `en`, 217 tokens, 3 env hits — keywords: `environments`×1, `carbon`×1, `sustainable`×1
13. [https://hydrax.io/intermediary-solutions](https://hydrax.io/intermediary-solutions) — `en`, 232 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
14. [https://hydrax.io/custody-solution](https://hydrax.io/custody-solution) — `en`, 231 tokens, 2 env hits — keywords: `carbon`×1, `sustainable`×1
15. [https://hydrax.io/enterprise-solutions/matching-engine](https://hydrax.io/enterprise-solutions/matching-engine) — `en`, 276 tokens, 3 env hits — keywords: `environments`×1, `carbon`×1, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 28
- `sustainable` × 17
- `bền vững` × 6
- `environments` × 2
- `environment` × 1
- `environmentally` × 1
- `sustainability` × 1
- `môi trường` × 1
- `thân thiện với môi trường` × 1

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
