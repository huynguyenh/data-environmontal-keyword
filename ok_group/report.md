# Word Count Report: https://www.okcoin.jp

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ja
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,050
- **env_word_count:** 2
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://okcoin.jp/](https://okcoin.jp/)

## Sources cited (pages crawled)

1. [https://okcoin.jp/](https://okcoin.jp/) — `en`, 8 tokens, 0 env hits
2. [https://okcoin.jp/pages/company/about.html](https://okcoin.jp/pages/company/about.html) — `en`, 68 tokens, 0 env hits
3. [https://okcoin.jp/pages/products/trade-rules.html](https://okcoin.jp/pages/products/trade-rules.html) — `ja`, 76 tokens, 0 env hits
4. [https://okcoin.jp/pages/products/staking.html](https://okcoin.jp/pages/products/staking.html) — `ja`, 457 tokens, 0 env hits
5. [https://okcoin.jp/pages/products/sys-requirements.html](https://okcoin.jp/pages/products/sys-requirements.html) — `en`, 93 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
6. [https://okcoin.jp/pages/products/deposit-withdraw.html](https://okcoin.jp/pages/products/deposit-withdraw.html) — `ja`, 52 tokens, 0 env hits
7. [https://okcoin.jp/pages/products/flash-deals.html](https://okcoin.jp/pages/products/flash-deals.html) — `ja`, 69 tokens, 0 env hits
8. [https://okcoin.jp/pages/products/fees.html](https://okcoin.jp/pages/products/fees.html) — `ja`, 78 tokens, 0 env hits
9. [https://okcoin.jp/pages/products/lending.html](https://okcoin.jp/pages/products/lending.html) — `ja`, 57 tokens, 0 env hits
10. [https://okcoin.jp/pages/products/recurring.html](https://okcoin.jp/pages/products/recurring.html) — `ja`, 43 tokens, 0 env hits
11. [https://okcoin.jp/btc-index](https://okcoin.jp/btc-index) — `mixed`, 3 tokens, 0 env hits
12. [https://okcoin.jp/pages/rules/solicitation.html](https://okcoin.jp/pages/rules/solicitation.html) — `ja`, 13 tokens, 0 env hits
13. [https://okcoin.jp/markets/news](https://okcoin.jp/markets/news) — `en`, 4 tokens, 0 env hits
14. [https://okcoin.jp/account/balance/reports/TransactionRecord](https://okcoin.jp/account/balance/reports/TransactionRecord) — `en`, 2 tokens, 0 env hits
15. [https://okcoin.jp/blog](https://okcoin.jp/blog) — `ja`, 27 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1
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
