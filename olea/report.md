# Word Count Report: https://www.olea.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,462
- **env_word_count:** 4
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://18.136.192.189/](https://18.136.192.189/)

## Sources cited (pages crawled)

1. [https://olea.net/](https://olea.net/) — `en`, 441 tokens, 0 env hits
2. [https://olea.net/technology/index.html](https://olea.net/technology/index.html) — `en`, 381 tokens, 0 env hits
3. [https://olea.net/company/index.html](https://olea.net/company/index.html) — `en`, 1,697 tokens, 0 env hits
4. [https://olea.net/olea-integrates-usdc-to-power-stablecoin-payments-in-global-trade/index.html](https://olea.net/olea-integrates-usdc-to-power-stablecoin-payments-in-global-trade/index.html) — `en`, 500 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://olea.net/funders/index.html](https://olea.net/funders/index.html) — `en`, 316 tokens, 0 env hits
6. [https://olea.net/capbay-and-olea-forge-strategic-partnership-to-financemalaysian-exporters/index.html](https://olea.net/capbay-and-olea-forge-strategic-partnership-to-financemalaysian-exporters/index.html) — `en`, 1,195 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://olea.net/olea-secures-us30-million-series-a-funding-to-accelerate-innovation-in-global-trade-finance/index.html](https://olea.net/olea-secures-us30-million-series-a-funding-to-accelerate-innovation-in-global-trade-finance/index.html) — `en`, 676 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://olea.net/zh-cn/index.html](https://olea.net/zh-cn/index.html) — `zh-cn`, 44 tokens, 0 env hits
9. [https://olea.net/suppliers/index.html](https://olea.net/suppliers/index.html) — `en`, 550 tokens, 0 env hits
10. [https://olea.net/buyers/index.html](https://olea.net/buyers/index.html) — `en`, 597 tokens, 0 env hits
11. [https://olea.net/zh-cn/technology/index.html](https://olea.net/zh-cn/technology/index.html) — `zh-cn`, 21 tokens, 0 env hits
12. [https://olea.net/zh-cn/company/index.html](https://olea.net/zh-cn/company/index.html) — `zh-cn`, 190 tokens, 0 env hits
13. [https://olea.net/us1-billion-throughput-and-grant-of-capital-market-services-cms-license/index.html](https://olea.net/us1-billion-throughput-and-grant-of-capital-market-services-cms-license/index.html) — `en`, 243 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://olea.net/index.html](https://olea.net/index.html) — `en`, 441 tokens, 0 env hits
15. [https://olea.net/zh-cn/suppliers/index.html](https://olea.net/zh-cn/suppliers/index.html) — `mixed`, 170 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4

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
