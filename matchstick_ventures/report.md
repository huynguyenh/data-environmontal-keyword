# Word Count Report: https://www.matchstick.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 13,623
- **env_word_count:** 10
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://matchstick.vc/](https://matchstick.vc/) — `en`, 1,383 tokens, 1 env hits — keywords: `energy`×1
2. [https://matchstick.vc/about](https://matchstick.vc/about) — `en`, 1,688 tokens, 1 env hits — keywords: `energy`×1
3. [https://matchstick.vc/companies/ordermark](https://matchstick.vc/companies/ordermark) — `en`, 653 tokens, 0 env hits
4. [https://matchstick.vc/news](https://matchstick.vc/news) — `en`, 885 tokens, 1 env hits — keywords: `energy`×1
5. [https://matchstick.vc/companies/soona](https://matchstick.vc/companies/soona) — `en`, 538 tokens, 0 env hits
6. [https://matchstick.vc/companies/parallax](https://matchstick.vc/companies/parallax) — `en`, 430 tokens, 0 env hits
7. [https://matchstick.vc/companies/tilt](https://matchstick.vc/companies/tilt) — `en`, 605 tokens, 0 env hits
8. [https://matchstick.vc/companies/airspace-link](https://matchstick.vc/companies/airspace-link) — `en`, 486 tokens, 0 env hits
9. [https://matchstick.vc/companies/river](https://matchstick.vc/companies/river) — `en`, 515 tokens, 0 env hits
10. [https://matchstick.vc/companies/base](https://matchstick.vc/companies/base) — `en`, 481 tokens, 0 env hits
11. [https://matchstick.vc/companies/stackhawk](https://matchstick.vc/companies/stackhawk) — `en`, 474 tokens, 1 env hits — keywords: `waterfall`×1
12. [https://matchstick.vc/team](https://matchstick.vc/team) — `en`, 2,653 tokens, 1 env hits — keywords: `energy`×1
13. [https://matchstick.vc/companies](https://matchstick.vc/companies) — `en`, 1,631 tokens, 5 env hits — keywords: `emissions`×2, `energy`×1, `water`×1, `waste`×1
14. [https://matchstick.vc/companies/spekit](https://matchstick.vc/companies/spekit) — `en`, 586 tokens, 0 env hits
15. [https://matchstick.vc/companies/fiveable](https://matchstick.vc/companies/fiveable) — `en`, 615 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `emissions` × 2
- `waterfall` × 1
- `water` × 1
- `waste` × 1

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
