# Word Count Report: https://www.itiger.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, zh (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,060
- **env_word_count:** 4
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://www.itiger.com/au/](https://www.itiger.com/au/)
- `zh` → [https://www.itiger.com/au/hans/](https://www.itiger.com/au/hans/)

## Sources cited (pages crawled)

1. [https://itiger.com/sg](https://itiger.com/sg) — `en`, 1,993 tokens, 0 env hits
2. [https://itiger.com/sg/commissions/fees/stocks_etf](https://itiger.com/sg/commissions/fees/stocks_etf) — `en`, 2,107 tokens, 0 env hits
3. [https://itiger.com/sg/about](https://itiger.com/sg/about) — `en`, 396 tokens, 0 env hits
4. [https://itiger.com/sg/commissions/fees](https://itiger.com/sg/commissions/fees) — `en`, 2,107 tokens, 0 env hits
5. [https://itiger.com/sg/commissions/fees/bond](https://itiger.com/sg/commissions/fees/bond) — `en`, 236 tokens, 0 env hits
6. [https://itiger.com/sg/commissions/others_fees/financing_interest_rates](https://itiger.com/sg/commissions/others_fees/financing_interest_rates) — `en`, 67 tokens, 0 env hits
7. [https://itiger.com/sg/commissions/fees/fund_mall](https://itiger.com/sg/commissions/fees/fund_mall) — `en`, 80 tokens, 0 env hits
8. [https://itiger.com/sg/commissions/fees/futures](https://itiger.com/sg/commissions/fees/futures) — `en`, 2,053 tokens, 4 env hits — keywords: `energy`×2, `natural`×2
9. [https://itiger.com/sg/about/license](https://itiger.com/sg/about/license) — `en`, 322 tokens, 0 env hits
10. [https://itiger.com/sg/commissions/cash_boost](https://itiger.com/sg/commissions/cash_boost) — `en`, 2,069 tokens, 0 env hits
11. [https://itiger.com/sg/commissions/cash_boost/stocks_etf](https://itiger.com/sg/commissions/cash_boost/stocks_etf) — `en`, 2,069 tokens, 0 env hits
12. [https://itiger.com/sg/about/news](https://itiger.com/sg/about/news) — `en`, 364 tokens, 0 env hits
13. [https://itiger.com/sg/commissions/fees/options_cbbcs](https://itiger.com/sg/commissions/fees/options_cbbcs) — `en`, 1,041 tokens, 0 env hits
14. [https://itiger.com/sg/commissions](https://itiger.com/sg/commissions) — `en`, 2,107 tokens, 0 env hits
15. [https://itiger.com/sg/hans/about](https://itiger.com/sg/hans/about) — `zh-cn`, 49 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `natural` × 2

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
