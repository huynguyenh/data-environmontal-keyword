# Word Count Report: https://cmia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,679
- **env_word_count:** 6
- **env_orientation_raw:** 0.16%

## Multi-language alternates declared by site

- `en` → [https://cmia.com/](https://cmia.com/)

## Sources cited (pages crawled)

1. [https://cmia.com/](https://cmia.com/) — `en`, 117 tokens, 0 env hits
2. [https://cmia.com/about](https://cmia.com/about) — `en`, 344 tokens, 3 env hits — keywords: `environmental`×1, `sustainability`×1, `sustainable`×1
3. [https://cmia.com/investments](https://cmia.com/investments) — `en`, 334 tokens, 0 env hits
4. [https://cmia.com/our-team](https://cmia.com/our-team) — `en`, 88 tokens, 0 env hits
5. [https://cmia.com/home](https://cmia.com/home) — `en`, 419 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://cmia.com/news](https://cmia.com/news) — `en`, 331 tokens, 0 env hits
7. [https://cmia.com/investment/the1916company](https://cmia.com/investment/the1916company) — `en`, 226 tokens, 0 env hits
8. [https://cmia.com/the-1916-company-launches-a-new-era-for-watch-enthusiasts](https://cmia.com/the-1916-company-launches-a-new-era-for-watch-enthusiasts) — `en`, 274 tokens, 0 env hits
9. [https://cmia.com/cmia-portfolio-company-watchbox-achieving-strong-revenue-and-profits-growth-despite-covid-19](https://cmia.com/cmia-portfolio-company-watchbox-achieving-strong-revenue-and-profits-growth-despite-covid-19) — `en`, 195 tokens, 0 env hits
10. [https://cmia.com/cmia-portfolio-company-oneberry-technologies-provides-advanced-digital-solution-to-smes-in-singapore](https://cmia.com/cmia-portfolio-company-oneberry-technologies-provides-advanced-digital-solution-to-smes-in-singapore) — `en`, 183 tokens, 0 env hits
11. [https://cmia.com/investment/bitsmedia](https://cmia.com/investment/bitsmedia) — `en`, 197 tokens, 0 env hits
12. [https://cmia.com/investment/tessaract](https://cmia.com/investment/tessaract) — `en`, 164 tokens, 0 env hits
13. [https://cmia.com/investment/ho-chi-minh-city-eco-tech-township](https://cmia.com/investment/ho-chi-minh-city-eco-tech-township) — `en`, 233 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://cmia.com/investment/oneberry](https://cmia.com/investment/oneberry) — `en`, 193 tokens, 1 env hits — keywords: `waterfront`×1
15. [https://cmia.com/investment/well-bright-international](https://cmia.com/investment/well-bright-international) — `en`, 381 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `environmental` × 1
- `sustainability` × 1
- `waterfront` × 1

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
