# Word Count Report: https://protein.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,610
- **env_word_count:** 10
- **env_orientation_raw:** 0.15%

## Multi-language alternates declared by site

- `en` → [https://protein.capital/](https://protein.capital/)

## Sources cited (pages crawled)

1. [https://protein.capital/](https://protein.capital/) — `en`, 410 tokens, 3 env hits — keywords: `preservation`×1, `emissions`×1, `environment`×1
2. [https://protein.capital/about](https://protein.capital/about) — `en`, 520 tokens, 1 env hits — keywords: `environment`×1
3. [https://protein.capital/responsible-gambling-australia](https://protein.capital/responsible-gambling-australia) — `en`, 465 tokens, 0 env hits
4. [https://protein.capital/portfolio](https://protein.capital/portfolio) — `en`, 103 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://protein.capital/press](https://protein.capital/press) — `en`, 289 tokens, 0 env hits
6. [https://protein.capital/funds](https://protein.capital/funds) — `en`, 202 tokens, 1 env hits — keywords: `emissions`×1
7. [https://protein.capital/invest](https://protein.capital/invest) — `en`, 408 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://protein.capital/gamble-the-feature](https://protein.capital/gamble-the-feature) — `en`, 568 tokens, 0 env hits
9. [https://protein.capital/finding-your-gaming-sanctuary-why-casitsu-casino-just-feels-right](https://protein.capital/finding-your-gaming-sanctuary-why-casitsu-casino-just-feels-right) — `en`, 416 tokens, 1 env hits — keywords: `environment`×1
10. [https://protein.capital/when-do-qld-pokies-reopen](https://protein.capital/when-do-qld-pokies-reopen) — `en`, 514 tokens, 0 env hits
11. [https://protein.capital/online-casinos-free-spins](https://protein.capital/online-casinos-free-spins) — `en`, 575 tokens, 0 env hits
12. [https://protein.capital/how-to-play-spinbit-in-australia](https://protein.capital/how-to-play-spinbit-in-australia) — `en`, 488 tokens, 0 env hits
13. [https://protein.capital/slot-machines-mansfield-ohio](https://protein.capital/slot-machines-mansfield-ohio) — `en`, 553 tokens, 1 env hits — keywords: `recharge`×1
14. [https://protein.capital/tombriches-casino-bonus-codes-2025](https://protein.capital/tombriches-casino-bonus-codes-2025) — `en`, 552 tokens, 1 env hits — keywords: `air`×1
15. [https://protein.capital/australia-online-casino-that-accepts-paypal](https://protein.capital/australia-online-casino-that-accepts-paypal) — `en`, 547 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `emissions` × 2
- `sustainable` × 2
- `preservation` × 1
- `recharge` × 1
- `air` × 1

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
