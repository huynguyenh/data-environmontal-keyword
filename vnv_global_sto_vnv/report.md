# Word Count Report: https://vnv.global

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,377
- **env_word_count:** 16
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://vnv.global/](https://vnv.global/)

## Sources cited (pages crawled)

1. [https://vnv.global/](https://vnv.global/) — `en`, 38 tokens, 0 env hits
2. [https://vnv.global/about](https://vnv.global/about) — `en`, 159 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://vnv.global/investor-relations/sustainability](https://vnv.global/investor-relations/sustainability) — `en`, 236 tokens, 10 env hits — keywords: `sustainability`×7, `sustainable`×2, `environment`×1
4. [https://vnv.global/investor-relations/share-information](https://vnv.global/investor-relations/share-information) — `en`, 84 tokens, 0 env hits
5. [https://vnv.global/investor-relations/financial-calendar](https://vnv.global/investor-relations/financial-calendar) — `en`, 42 tokens, 0 env hits
6. [https://vnv.global/investor-relations/rightsissue2023](https://vnv.global/investor-relations/rightsissue2023) — `en`, 1,264 tokens, 0 env hits
7. [https://vnv.global/investor-relations/financial-reports](https://vnv.global/investor-relations/financial-reports) — `en`, 468 tokens, 4 env hits — keywords: `sustainability`×4
8. [https://vnv.global/investor-relations/general-meetings](https://vnv.global/investor-relations/general-meetings) — `en`, 1,248 tokens, 0 env hits
9. [https://vnv.global/investor-relations/press-releases](https://vnv.global/investor-relations/press-releases) — `en`, 7 tokens, 0 env hits
10. [https://vnv.global/investor-relations/ownership-structure](https://vnv.global/investor-relations/ownership-structure) — `en`, 552 tokens, 0 env hits
11. [https://vnv.global/investor-relations/insiders](https://vnv.global/investor-relations/insiders) — `sv`, 1,789 tokens, 0 env hits
12. [https://vnv.global/investor-relations/bonds](https://vnv.global/investor-relations/bonds) — `en`, 141 tokens, 0 env hits
13. [https://vnv.global/investor-relations](https://vnv.global/investor-relations) — `en`, 76 tokens, 0 env hits
14. [https://vnv.global/investor-relations/directed-share-issue](https://vnv.global/investor-relations/directed-share-issue) — `en`, 1,087 tokens, 0 env hits
15. [https://vnv.global/investments](https://vnv.global/investments) — `en`, 2,186 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 12
- `sustainable` × 3
- `environment` × 1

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
