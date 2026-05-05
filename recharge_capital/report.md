# Word Count Report: https://www.rechargecapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,150
- **env_word_count:** 58
- **env_orientation_raw:** 1.84%

## Sources cited (pages crawled)

1. [https://rechargecapital.com/](https://rechargecapital.com/) — `en`, 209 tokens, 5 env hits — keywords: `recharge`×4, `climate`×1
2. [https://rechargecapital.com/impact](https://rechargecapital.com/impact) — `en`, 189 tokens, 5 env hits — keywords: `recharge`×5
3. [https://rechargecapital.com/what-we-do](https://rechargecapital.com/what-we-do) — `en`, 499 tokens, 5 env hits — keywords: `recharge`×4, `sustainable`×1
4. [https://rechargecapital.com//themes/womens-healthcare](https://rechargecapital.com//themes/womens-healthcare) — `en`, 197 tokens, 2 env hits — keywords: `fertilization`×1, `recharge`×1
5. [https://rechargecapital.com/team](https://rechargecapital.com/team) — `en`, 228 tokens, 5 env hits — keywords: `recharge`×5
6. [https://rechargecapital.com/news](https://rechargecapital.com/news) — `en`, 220 tokens, 6 env hits — keywords: `recharge`×6
7. [https://rechargecapital.com/themes/womens-healthcare](https://rechargecapital.com/themes/womens-healthcare) — `en`, 197 tokens, 2 env hits — keywords: `fertilization`×1, `recharge`×1
8. [https://rechargecapital.com/themes/fintech-infrastructure](https://rechargecapital.com/themes/fintech-infrastructure) — `en`, 151 tokens, 1 env hits — keywords: `recharge`×1
9. [https://rechargecapital.com/themes/synthetic-biology](https://rechargecapital.com/themes/synthetic-biology) — `en`, 148 tokens, 1 env hits — keywords: `recharge`×1
10. [https://rechargecapital.com/themes/digital-assets](https://rechargecapital.com/themes/digital-assets) — `en`, 134 tokens, 1 env hits — keywords: `recharge`×1
11. [https://rechargecapital.com/themes/semiconductor-enablements](https://rechargecapital.com/themes/semiconductor-enablements) — `en`, 119 tokens, 2 env hits — keywords: `energy`×1, `recharge`×1
12. [https://rechargecapital.com/news?6ccb0931_page=2](https://rechargecapital.com/news?6ccb0931_page=2) — `en`, 220 tokens, 6 env hits — keywords: `recharge`×6
13. [https://rechargecapital.com/news?38a6e2c7_page=2](https://rechargecapital.com/news?38a6e2c7_page=2) — `en`, 220 tokens, 6 env hits — keywords: `recharge`×6
14. [https://rechargecapital.com/news?923888f4_page=2](https://rechargecapital.com/news?923888f4_page=2) — `en`, 199 tokens, 5 env hits — keywords: `recharge`×5
15. [https://rechargecapital.com/news?6ccb0931_page=1](https://rechargecapital.com/news?6ccb0931_page=1) — `en`, 220 tokens, 6 env hits — keywords: `recharge`×6

## Env-word breakdown (matched, in original language)

- `recharge` × 53
- `fertilization` × 2
- `climate` × 1
- `sustainable` × 1
- `energy` × 1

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
