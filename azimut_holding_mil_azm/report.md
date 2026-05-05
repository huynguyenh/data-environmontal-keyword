# Word Count Report: https://www.azimut-group.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,046
- **env_word_count:** 45
- **env_orientation_raw:** 0.89%

## Sources cited (pages crawled)

1. [https://azimut-group.com/](https://azimut-group.com/) — `en`, 403 tokens, 7 env hits — keywords: `sustainability`×3, `sustainable`×1, `environment`×1, `energy`×1, `emissions`×1
2. [https://azimut-group.com/sustainability](https://azimut-group.com/sustainability) — `en`, 562 tokens, 36 env hits — keywords: `environmental`×8, `sustainability`×7, `sustainable`×6, `climate`×5, `environment`×4, `carbon`×2, `energy`×2, `emissions`×2
3. [https://azimut-group.com/media](https://azimut-group.com/media) — `en`, 138 tokens, 0 env hits
4. [https://azimut-group.com/public-private-markets](https://azimut-group.com/public-private-markets) — `en`, 1,050 tokens, 0 env hits
5. [https://azimut-group.com/investor-relations/analyst-coverage](https://azimut-group.com/investor-relations/analyst-coverage) — `en`, 96 tokens, 0 env hits
6. [https://azimut-group.com/international-presence](https://azimut-group.com/international-presence) — `en`, 23 tokens, 0 env hits
7. [https://azimut-group.com/structure](https://azimut-group.com/structure) — `en`, 17 tokens, 0 env hits
8. [https://azimut-group.com/investor-relations/financial-calendar](https://azimut-group.com/investor-relations/financial-calendar) — `en`, 28 tokens, 0 env hits
9. [https://azimut-group.com/corporate-investment-banking](https://azimut-group.com/corporate-investment-banking) — `en`, 549 tokens, 0 env hits
10. [https://azimut-group.com/our-identity](https://azimut-group.com/our-identity) — `en`, 566 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
11. [https://azimut-group.com/wealth-management](https://azimut-group.com/wealth-management) — `en`, 926 tokens, 0 env hits
12. [https://azimut-group.com/investor-relations/financial-statements](https://azimut-group.com/investor-relations/financial-statements) — `en`, 62 tokens, 0 env hits
13. [https://azimut-group.com/governance](https://azimut-group.com/governance) — `en`, 490 tokens, 0 env hits
14. [https://azimut-group.com/life-pension](https://azimut-group.com/life-pension) — `en`, 130 tokens, 0 env hits
15. [https://azimut-group.com/investor-relations/factsheet](https://azimut-group.com/investor-relations/factsheet) — `en`, 6 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 11
- `sustainable` × 8
- `environmental` × 8
- `environment` × 5
- `climate` × 5
- `energy` × 3
- `emissions` × 3
- `carbon` × 2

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
