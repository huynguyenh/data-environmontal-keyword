# Word Count Report: https://www.2be.lu

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,515
- **env_word_count:** 24
- **env_orientation_raw:** 0.37%

## Multi-language alternates declared by site

- `en` → [https://2be.lu/](https://2be.lu/)

## Sources cited (pages crawled)

1. [https://2be.lu/](https://2be.lu/) — `en`, 324 tokens, 0 env hits
2. [https://2be.lu/about-us](https://2be.lu/about-us) — `en`, 86 tokens, 0 env hits
3. [https://2be.lu/portfolio](https://2be.lu/portfolio) — `en`, 182 tokens, 1 env hits — keywords: `climate`×1
4. [https://2be.lu/o-nas](https://2be.lu/o-nas) — `en`, 26 tokens, 0 env hits
5. [https://2be.lu/news](https://2be.lu/news) — `en`, 426 tokens, 2 env hits — keywords: `energy`×2
6. [https://2be.lu/news/2be-lu-leads-e1m-funding-round-for-uk-property-management-platform](https://2be.lu/news/2be-lu-leads-e1m-funding-round-for-uk-property-management-platform) — `en`, 402 tokens, 0 env hits
7. [https://2be.lu/news/chattermill-raises-8m-to-accelerate-global-expansion](https://2be.lu/news/chattermill-raises-8m-to-accelerate-global-expansion) — `en`, 608 tokens, 0 env hits
8. [https://2be.lu/news/sensorflow-raises-us-2-7-mil-in-series-a-funding](https://2be.lu/news/sensorflow-raises-us-2-7-mil-in-series-a-funding) — `en`, 688 tokens, 16 env hits — keywords: `energy`×13, `sustainability`×2, `sustainable`×1
9. [https://2be.lu/news/swiftr-adds-a-fresh-capital-investment-round](https://2be.lu/news/swiftr-adds-a-fresh-capital-investment-round) — `en`, 232 tokens, 0 env hits
10. [https://2be.lu/news/8-millions-d-euros-leves-chattermill-le-bon-coup-du-ceo-de-vnx](https://2be.lu/news/8-millions-d-euros-leves-chattermill-le-bon-coup-du-ceo-de-vnx) — `fr`, 331 tokens, 0 env hits
11. [https://2be.lu/news/from-sweden-to-luxembourg-swiftr-has-arrived](https://2be.lu/news/from-sweden-to-luxembourg-swiftr-has-arrived) — `en`, 633 tokens, 0 env hits
12. [https://2be.lu/news/fond-2be-lu-investments-i-bogdan-yarovoj-poluchili-okolo-13-3-v-ticketscloud](https://2be.lu/news/fond-2be-lu-investments-i-bogdan-yarovoj-poluchili-okolo-13-3-v-ticketscloud) — `ru`, 145 tokens, 0 env hits
13. [https://2be.lu/news/tokenization-of-investments-in-vc-funds](https://2be.lu/news/tokenization-of-investments-in-vc-funds) — `en`, 1,305 tokens, 1 env hits — keywords: `natural`×1
14. [https://2be.lu/news/sensorflow-raises-us-8-3m-in-series-a-round](https://2be.lu/news/sensorflow-raises-us-8-3m-in-series-a-round) — `en`, 573 tokens, 4 env hits — keywords: `energy`×3, `sustainability`×1
15. [https://2be.lu/news/2be-lu-investments-becomes-a-cornerstone-investor-in-the-latest-round-of-sprii-startup](https://2be.lu/news/2be-lu-investments-becomes-a-cornerstone-investor-in-the-latest-round-of-sprii-startup) — `en`, 554 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 18
- `sustainability` × 3
- `climate` × 1
- `sustainable` × 1
- `natural` × 1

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
