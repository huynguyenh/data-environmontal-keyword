# Word Count Report: https://www.artafinance.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 31,431
- **env_word_count:** 10
- **env_orientation_raw:** 0.03%

## Sources cited (pages crawled)

1. [https://artafinance.com/](https://artafinance.com/) — `en`, 4,958 tokens, 3 env hits — keywords: `environment`×1, `waterfall`×1, `preservation`×1
2. [https://artafinance.com/about](https://artafinance.com/about) — `en`, 1,031 tokens, 0 env hits
3. [https://artafinance.com/global/about](https://artafinance.com/global/about) — `en`, 1,031 tokens, 0 env hits
4. [https://artafinance.com/product/direct-indexing](https://artafinance.com/product/direct-indexing) — `en`, 1,054 tokens, 1 env hits — keywords: `wasted`×1
5. [https://artafinance.com/product/structured-investments](https://artafinance.com/product/structured-investments) — `en`, 2,838 tokens, 0 env hits
6. [https://artafinance.com/overview](https://artafinance.com/overview) — `en`, 744 tokens, 0 env hits
7. [https://artafinance.com/partner](https://artafinance.com/partner) — `en`, 492 tokens, 0 env hits
8. [https://artafinance.com/episode/brett-king](https://artafinance.com/episode/brett-king) — `en`, 471 tokens, 0 env hits
9. [https://artafinance.com/pricing](https://artafinance.com/pricing) — `en`, 320 tokens, 0 env hits
10. [https://artafinance.com/disclosures](https://artafinance.com/disclosures) — `en`, 10,884 tokens, 1 env hits — keywords: `preservation`×1
11. [https://artafinance.com/ai-for-wealth](https://artafinance.com/ai-for-wealth) — `en`, 985 tokens, 0 env hits
12. [https://artafinance.com/cash](https://artafinance.com/cash) — `en`, 293 tokens, 0 env hits
13. [https://artafinance.com/episode/rahul-roy-chowdhury](https://artafinance.com/episode/rahul-roy-chowdhury) — `en`, 532 tokens, 0 env hits
14. [https://artafinance.com/hy-cash-reserve](https://artafinance.com/hy-cash-reserve) — `en`, 1,326 tokens, 2 env hits — keywords: `environment`×1, `environments`×1
15. [https://artafinance.com/insights](https://artafinance.com/insights) — `en`, 4,472 tokens, 3 env hits — keywords: `environment`×1, `waterfall`×1, `preservation`×1

## Env-word breakdown (matched, in original language)

- `environment` × 3
- `preservation` × 3
- `waterfall` × 2
- `wasted` × 1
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
