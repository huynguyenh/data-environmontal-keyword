# Word Count Report: https://www.uphonestcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,717
- **env_word_count:** 5
- **env_orientation_raw:** 0.07%

## Sources cited (pages crawled)

1. [https://uphonestcapital.com/](https://uphonestcapital.com/) — `en`, 585 tokens, 0 env hits
2. [https://uphonestcapital.com/portfolios?tab=tab-featured](https://uphonestcapital.com/portfolios?tab=tab-featured) — `en`, 1,392 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://uphonestcapital.com/portfolios/billiontoone](https://uphonestcapital.com/portfolios/billiontoone) — `en`, 334 tokens, 0 env hits
4. [https://uphonestcapital.com/portfolios](https://uphonestcapital.com/portfolios) — `en`, 1,392 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://uphonestcapital.com/portfolios/instacart](https://uphonestcapital.com/portfolios/instacart) — `en`, 326 tokens, 0 env hits
6. [https://uphonestcapital.com/portfolios/turing](https://uphonestcapital.com/portfolios/turing) — `en`, 339 tokens, 0 env hits
7. [https://uphonestcapital.com/portfolios/noah-medical](https://uphonestcapital.com/portfolios/noah-medical) — `en`, 217 tokens, 0 env hits
8. [https://uphonestcapital.com/team](https://uphonestcapital.com/team) — `en`, 98 tokens, 0 env hits
9. [https://uphonestcapital.com/portfolios/genspark](https://uphonestcapital.com/portfolios/genspark) — `en`, 204 tokens, 0 env hits
10. [https://uphonestcapital.com/portfolios/lime](https://uphonestcapital.com/portfolios/lime) — `en`, 303 tokens, 3 env hits — keywords: `sustainable`×2, `carbon`×1
11. [https://uphonestcapital.com/portfolios/theta](https://uphonestcapital.com/portfolios/theta) — `en`, 329 tokens, 0 env hits
12. [https://uphonestcapital.com/portfolios/checkr](https://uphonestcapital.com/portfolios/checkr) — `en`, 311 tokens, 0 env hits
13. [https://uphonestcapital.com/portfolios/hims](https://uphonestcapital.com/portfolios/hims) — `en`, 305 tokens, 0 env hits
14. [https://uphonestcapital.com/portfolios/astranis](https://uphonestcapital.com/portfolios/astranis) — `en`, 286 tokens, 0 env hits
15. [https://uphonestcapital.com/portfolios/ironclad](https://uphonestcapital.com/portfolios/ironclad) — `en`, 296 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 2
- `sustainable` × 2
- `carbon` × 1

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
