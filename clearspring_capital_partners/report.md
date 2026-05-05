# Word Count Report: https://www.cscap.ca

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 42,204
- **env_word_count:** 4
- **env_orientation_raw:** 0.01%

## Sources cited (pages crawled)

1. [https://cscap.ca/](https://cscap.ca/) — `en`, 2,979 tokens, 0 env hits
2. [https://cscap.ca/about](https://cscap.ca/about) — `en`, 2,743 tokens, 1 env hits — keywords: `sustainable`×1
3. [https://cscap.ca/fr/about?cs_lang_switch=fr](https://cscap.ca/fr/about?cs_lang_switch=fr) — `en`, 2,860 tokens, 0 env hits
4. [https://cscap.ca/about?cs_lang_switch=en](https://cscap.ca/about?cs_lang_switch=en) — `en`, 2,743 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://cscap.ca/fr/about](https://cscap.ca/fr/about) — `en`, 2,860 tokens, 0 env hits
6. [https://cscap.ca/portfolio-companies](https://cscap.ca/portfolio-companies) — `en`, 2,579 tokens, 0 env hits
7. [https://cscap.ca/team](https://cscap.ca/team) — `en`, 2,688 tokens, 0 env hits
8. [https://cscap.ca/fr?cs_lang_switch=fr](https://cscap.ca/fr?cs_lang_switch=fr) — `en`, 3,202 tokens, 0 env hits
9. [https://cscap.ca/?cs_lang_switch=en](https://cscap.ca/?cs_lang_switch=en) — `en`, 2,979 tokens, 0 env hits
10. [https://cscap.ca/investment-strategy](https://cscap.ca/investment-strategy) — `en`, 3,447 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
11. [https://cscap.ca/news](https://cscap.ca/news) — `en`, 3,161 tokens, 0 env hits
12. [https://cscap.ca/team-member](https://cscap.ca/team-member) — `?`, 0 tokens, 0 env hits
13. [https://cscap.ca/portfolio-details](https://cscap.ca/portfolio-details) — `en`, 2,759 tokens, 0 env hits
14. [https://cscap.ca/fr](https://cscap.ca/fr) — `en`, 3,202 tokens, 0 env hits
15. [https://cscap.ca/fr/investment-strategy](https://cscap.ca/fr/investment-strategy) — `en`, 4,002 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 3
- `sustainability` × 1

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
