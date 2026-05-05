# Word Count Report: https://www.csquared.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,646
- **env_word_count:** 7
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://csquared.com/](https://csquared.com/)

## Sources cited (pages crawled)

1. [https://csquared.com/](https://csquared.com/) — `en`, 452 tokens, 0 env hits
2. [https://csquared.com/corporate-social-responsibility-csr](https://csquared.com/corporate-social-responsibility-csr) — `en`, 347 tokens, 5 env hits — keywords: `sustainability`×1, `environment`×1, `environmental`×1, `conservation`×1, `sustainable`×1
3. [https://csquared.com/about-us](https://csquared.com/about-us) — `en`, 382 tokens, 0 env hits
4. [https://csquared.com/csquared-phase3-and-sbin-commission-lagos-to-accra-terrestrial-fibre-route-strengthening-west-africas-digital-resilience](https://csquared.com/csquared-phase3-and-sbin-commission-lagos-to-accra-terrestrial-fibre-route-strengthening-west-africas-digital-resilience) — `en`, 1,207 tokens, 0 env hits
5. [https://csquared.com/products-services](https://csquared.com/products-services) — `en`, 377 tokens, 0 env hits
6. [https://csquared.com/our-markets](https://csquared.com/our-markets) — `en`, 275 tokens, 0 env hits
7. [https://csquared.com/our-culture](https://csquared.com/our-culture) — `en`, 570 tokens, 2 env hits — keywords: `energy`×1, `environment`×1
8. [https://csquared.com/csquareds-women-celebrate-mentees-graduation-from-medical-school](https://csquared.com/csquareds-women-celebrate-mentees-graduation-from-medical-school) — `en`, 789 tokens, 0 env hits
9. [https://csquared.com/liberia](https://csquared.com/liberia) — `en`, 468 tokens, 0 env hits
10. [https://csquared.com/togo](https://csquared.com/togo) — `en`, 594 tokens, 0 env hits
11. [https://csquared.com/our-team](https://csquared.com/our-team) — `en`, 136 tokens, 0 env hits
12. [https://csquared.com/news](https://csquared.com/news) — `en`, 306 tokens, 0 env hits
13. [https://csquared.com/ghana](https://csquared.com/ghana) — `en`, 568 tokens, 0 env hits
14. [https://csquared.com/uganda](https://csquared.com/uganda) — `en`, 536 tokens, 0 env hits
15. [https://csquared.com/drc](https://csquared.com/drc) — `en`, 639 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `sustainability` × 1
- `environmental` × 1
- `conservation` × 1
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
