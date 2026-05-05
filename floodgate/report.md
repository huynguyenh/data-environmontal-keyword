# Word Count Report: https://www.floodgate.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 15,951
- **env_word_count:** 18
- **env_orientation_raw:** 0.11%

## Sources cited (pages crawled)

1. [https://floodgate.com/](https://floodgate.com/) — `en`, 206 tokens, 0 env hits
2. [https://floodgate.com/beliefs](https://floodgate.com/beliefs) — `en`, 494 tokens, 0 env hits
3. [https://floodgate.com/companies](https://floodgate.com/companies) — `en`, 2,624 tokens, 14 env hits — keywords: `energy`×8, `carbon`×3, `climate`×2, `natural`×1
4. [https://floodgate.com/insights](https://floodgate.com/insights) — `en`, 590 tokens, 0 env hits
5. [https://floodgate.com/team](https://floodgate.com/team) — `en`, 499 tokens, 0 env hits
6. [https://floodgate.com/insights?47dd18c4_page=2](https://floodgate.com/insights?47dd18c4_page=2) — `en`, 400 tokens, 0 env hits
7. [https://floodgate.com/insights?47dd18c4_page=1](https://floodgate.com/insights?47dd18c4_page=1) — `en`, 590 tokens, 0 env hits
8. [https://floodgate.com/insights/languaging-the-software-of-belief](https://floodgate.com/insights/languaging-the-software-of-belief) — `en`, 1,534 tokens, 0 env hits
9. [https://floodgate.com/insights/from-found-revenue-to-found-health](https://floodgate.com/insights/from-found-revenue-to-found-health) — `en`, 999 tokens, 0 env hits
10. [https://floodgate.com/insights/the-heresy-of-breakthrough-startups](https://floodgate.com/insights/the-heresy-of-breakthrough-startups) — `en`, 2,347 tokens, 3 env hits — keywords: `air`×1, `energy`×1, `wasted`×1
11. [https://floodgate.com/insights/era-of-mass-cognition](https://floodgate.com/insights/era-of-mass-cognition) — `en`, 1,764 tokens, 0 env hits
12. [https://floodgate.com/insights/the-reframe-is-the-startup](https://floodgate.com/insights/the-reframe-is-the-startup) — `en`, 1,596 tokens, 1 env hits — keywords: `energy`×1
13. [https://floodgate.com/insights/superbuilders-and-superthinkers](https://floodgate.com/insights/superbuilders-and-superthinkers) — `en`, 967 tokens, 0 env hits
14. [https://floodgate.com/team/mike-maples-jr](https://floodgate.com/team/mike-maples-jr) — `en`, 654 tokens, 0 env hits
15. [https://floodgate.com/team/ann-miura-ko](https://floodgate.com/team/ann-miura-ko) — `en`, 687 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `carbon` × 3
- `climate` × 2
- `natural` × 1
- `air` × 1
- `wasted` × 1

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
