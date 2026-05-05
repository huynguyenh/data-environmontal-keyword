# Word Count Report: https://caladan.xyz

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,166
- **env_word_count:** 12
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://caladan.xyz/](https://caladan.xyz/)

## Sources cited (pages crawled)

1. [https://caladan.xyz/](https://caladan.xyz/) — `en`, 1,103 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
2. [https://caladan.xyz/defi-solutions](https://caladan.xyz/defi-solutions) — `?`, 0 tokens, 0 env hits
3. [https://caladan.xyz/who-we-are](https://caladan.xyz/who-we-are) — `en`, 627 tokens, 1 env hits — keywords: `energy`×1
4. [https://caladan.xyz/methods-for-creating-more-efficient-algorithms-for-crypto-trading](https://caladan.xyz/methods-for-creating-more-efficient-algorithms-for-crypto-trading) — `en`, 2,198 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
5. [https://caladan.xyz/important-disclosure](https://caladan.xyz/important-disclosure) — `en`, 610 tokens, 0 env hits
6. [https://caladan.xyz/the-road-to-token-listing-success-part-ii-listing-and-launch](https://caladan.xyz/the-road-to-token-listing-success-part-ii-listing-and-launch) — `en`, 3,033 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://caladan.xyz/investments](https://caladan.xyz/investments) — `en`, 355 tokens, 0 env hits
8. [https://caladan.xyz/otc-trading](https://caladan.xyz/otc-trading) — `en`, 387 tokens, 2 env hits — keywords: `sustainable`×1, `preservation`×1
9. [https://caladan.xyz/market-making](https://caladan.xyz/market-making) — `en`, 848 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
10. [https://caladan.xyz/blog](https://caladan.xyz/blog) — `en`, 95 tokens, 0 env hits
11. [https://caladan.xyz/term](https://caladan.xyz/term) — `en`, 3,812 tokens, 0 env hits
12. [https://caladan.xyz/retainer-vs-options](https://caladan.xyz/retainer-vs-options) — `en`, 1,882 tokens, 1 env hits — keywords: `conserve`×1
13. [https://caladan.xyz/defi](https://caladan.xyz/defi) — `en`, 167 tokens, 0 env hits
14. [https://caladan.xyz/api-liquidity](https://caladan.xyz/api-liquidity) — `en`, 349 tokens, 0 env hits
15. [https://caladan.xyz/caladan-announces-options-and-structured-products-desk](https://caladan.xyz/caladan-announces-options-and-structured-products-desk) — `en`, 700 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `sustainability` × 2
- `environments` × 1
- `energy` × 1
- `environment` × 1
- `preservation` × 1
- `conserve` × 1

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
