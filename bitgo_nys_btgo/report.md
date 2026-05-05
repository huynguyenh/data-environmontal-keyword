# Word Count Report: https://www.bitgo.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, es, pt, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,450
- **env_word_count:** 4
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://www.bitgo.com/en-eu/](https://www.bitgo.com/en-eu/)
- `es` → [https://www.bitgo.com/es-mx/](https://www.bitgo.com/es-mx/)
- `pt` → [https://www.bitgo.com/pt-br/](https://www.bitgo.com/pt-br/)
- `ja` → [https://www.bitgo.com/ja-jp/](https://www.bitgo.com/ja-jp/)

## Sources cited (pages crawled)

1. [https://bitgo.com/](https://bitgo.com/) — `en`, 552 tokens, 0 env hits
2. [https://bitgo.com/company/about-us](https://bitgo.com/company/about-us) — `en`, 311 tokens, 1 env hits — keywords: `environment`×1
3. [https://bitgo.com/uk/company/about-us](https://bitgo.com/uk/company/about-us) — `en`, 312 tokens, 1 env hits — keywords: `environment`×1
4. [https://bitgo.com/en-eu/company/about-us](https://bitgo.com/en-eu/company/about-us) — `en`, 311 tokens, 1 env hits — keywords: `environment`×1
5. [https://bitgo.com/es-mx/company/about-us](https://bitgo.com/es-mx/company/about-us) — `es`, 305 tokens, 0 env hits
6. [https://bitgo.com/pt-br/company/about-us](https://bitgo.com/pt-br/company/about-us) — `pt`, 396 tokens, 0 env hits
7. [https://bitgo.com/ja-jp/company/about-us](https://bitgo.com/ja-jp/company/about-us) — `pt`, 253 tokens, 0 env hits
8. [https://bitgo.com/products/bitcoin-staking](https://bitgo.com/products/bitcoin-staking) — `en`, 403 tokens, 0 env hits
9. [https://bitgo.com/solutions/exchanges](https://bitgo.com/solutions/exchanges) — `en`, 447 tokens, 0 env hits
10. [https://bitgo.com/company/ventures](https://bitgo.com/company/ventures) — `en`, 404 tokens, 0 env hits
11. [https://bitgo.com/solutions/investors](https://bitgo.com/solutions/investors) — `en`, 547 tokens, 0 env hits
12. [https://bitgo.com/products/collateral-management](https://bitgo.com/products/collateral-management) — `en`, 151 tokens, 0 env hits
13. [https://bitgo.com/products/stablecoins](https://bitgo.com/products/stablecoins) — `en`, 419 tokens, 0 env hits
14. [https://bitgo.com/products/qualified-custody](https://bitgo.com/products/qualified-custody) — `en`, 363 tokens, 1 env hits — keywords: `environments`×1
15. [https://bitgo.com/products/wealth-management](https://bitgo.com/products/wealth-management) — `en`, 276 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `environments` × 1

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
