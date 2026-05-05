# Word Count Report: https://www.pilon.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,481
- **env_word_count:** 17
- **env_orientation_raw:** 0.38%

## Multi-language alternates declared by site

- `en` → [https://pilon.sg/](https://pilon.sg/)

## Sources cited (pages crawled)

1. [https://pilon.sg/](https://pilon.sg/) — `en`, 575 tokens, 0 env hits
2. [https://pilon.sg/company](https://pilon.sg/company) — `en`, 452 tokens, 0 env hits
3. [https://pilon.sg/distributor-financing](https://pilon.sg/distributor-financing) — `en`, 437 tokens, 0 env hits
4. [https://pilon.sg/stage](https://pilon.sg/stage) — `?`, 0 tokens, 0 env hits
5. [https://pilon.sg/banking](https://pilon.sg/banking) — `en`, 188 tokens, 0 env hits
6. [https://pilon.sg/get-started](https://pilon.sg/get-started) — `en`, 34 tokens, 0 env hits
7. [https://pilon.sg/news](https://pilon.sg/news) — `en`, 544 tokens, 0 env hits
8. [https://pilon.sg/supply-chain-financing-interview-with-anc](https://pilon.sg/supply-chain-financing-interview-with-anc) — `en`, 236 tokens, 0 env hits
9. [https://pilon.sg/developer-api-login](https://pilon.sg/developer-api-login) — `en`, 7 tokens, 0 env hits
10. [https://pilon.sg/robinsons-bank-wins-performance-award-at-jg-summit-holding](https://pilon.sg/robinsons-bank-wins-performance-award-at-jg-summit-holding) — `en`, 296 tokens, 0 env hits
11. [https://pilon.sg/banco-san-vincente-x-pilon](https://pilon.sg/banco-san-vincente-x-pilon) — `en`, 282 tokens, 0 env hits
12. [https://pilon.sg/enterprise](https://pilon.sg/enterprise) — `en`, 506 tokens, 3 env hits — keywords: `environment`×1, `sustainable`×1, `preserving`×1
13. [https://pilon.sg/green-financing](https://pilon.sg/green-financing) — `en`, 272 tokens, 13 env hits — keywords: `sustainability`×7, `sustainable`×3, `environmental`×2, `emissions`×1
14. [https://pilon.sg/reverse-supply-chain-financing](https://pilon.sg/reverse-supply-chain-financing) — `en`, 353 tokens, 1 env hits — keywords: `environment`×1
15. [https://pilon.sg/retailer-financing](https://pilon.sg/retailer-financing) — `en`, 299 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 7
- `sustainable` × 4
- `environment` × 2
- `environmental` × 2
- `preserving` × 1
- `emissions` × 1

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
