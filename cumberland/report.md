# Word Count Report: https://www.cumberland.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,094
- **env_word_count:** 15
- **env_orientation_raw:** 0.25%

## Sources cited (pages crawled)

1. [https://cumberland.io/](https://cumberland.io/) — `en`, 411 tokens, 0 env hits
2. [https://cumberland.io/about](https://cumberland.io/about) — `en`, 283 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://cumberland.io/products-we-trade](https://cumberland.io/products-we-trade) — `en`, 167 tokens, 0 env hits
4. [https://cumberland.io/innovations](https://cumberland.io/innovations) — `en`, 233 tokens, 11 env hits — keywords: `climate`×3, `environmental`×2, `carbon`×2, `energy`×2, `pollution`×1, `natural`×1
5. [https://cumberland.io/news](https://cumberland.io/news) — `en`, 215 tokens, 0 env hits
6. [https://cumberland.io/compliance](https://cumberland.io/compliance) — `en`, 47 tokens, 0 env hits
7. [https://cumberland.io/updates](https://cumberland.io/updates) — `en`, 211 tokens, 0 env hits
8. [https://cumberland.io/california-privacy-notice](https://cumberland.io/california-privacy-notice) — `en`, 3,020 tokens, 0 env hits
9. [https://cumberland.io/policy](https://cumberland.io/policy) — `en`, 238 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://cumberland.io/portfolio-company-news](https://cumberland.io/portfolio-company-news) — `en`, 521 tokens, 1 env hits — keywords: `environment`×1
11. [https://cumberland.io/portfolio-company-news/page/1](https://cumberland.io/portfolio-company-news/page/1) — `en`, 521 tokens, 1 env hits — keywords: `environment`×1
12. [https://cumberland.io/portfolio-company-news/bloomberg-bitcoin-swoon-sets-off-cascade-of-liquidations-of-bullish-bets](https://cumberland.io/portfolio-company-news/bloomberg-bitcoin-swoon-sets-off-cascade-of-liquidations-of-bullish-bets) — `en`, 63 tokens, 0 env hits
13. [https://cumberland.io/portfolio-company-news/coindesk-depin-is-venture-capitalists-latest-crypto-obsession](https://cumberland.io/portfolio-company-news/coindesk-depin-is-venture-capitalists-latest-crypto-obsession) — `en`, 68 tokens, 0 env hits
14. [https://cumberland.io/portfolio-company-news/cumberland-labs-launches-hubz](https://cumberland.io/portfolio-company-news/cumberland-labs-launches-hubz) — `en`, 38 tokens, 0 env hits
15. [https://cumberland.io/portfolio-company-news/cumberland-labs-unveils-saas-api-for-public-blockchains-and-defi-protocols](https://cumberland.io/portfolio-company-news/cumberland-labs-unveils-saas-api-for-public-blockchains-and-defi-protocols) — `en`, 58 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 3
- `sustainable` × 2
- `environmental` × 2
- `carbon` × 2
- `energy` × 2
- `environment` × 2
- `pollution` × 1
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
