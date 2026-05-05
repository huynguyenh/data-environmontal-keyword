# Word Count Report: https://www.basepar.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,430
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://basepar.com/](https://basepar.com/)

## Sources cited (pages crawled)

1. [https://basepar.com/](https://basepar.com/) — `en`, 48 tokens, 0 env hits
2. [https://basepar.com/mission](https://basepar.com/mission) — `fr`, 6 tokens, 0 env hits
3. [https://basepar.com/people](https://basepar.com/people) — `es`, 25 tokens, 0 env hits
4. [https://basepar.com/cdn-cgi/l/email-protection](https://basepar.com/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
5. [https://basepar.com/companies](https://basepar.com/companies) — `en`, 223 tokens, 0 env hits
6. [https://basepar.com/firm/announcing-base-growth-ii](https://basepar.com/firm/announcing-base-growth-ii) — `en`, 344 tokens, 0 env hits
7. [https://basepar.com/firm/what-happened-at-the-base-enterprise-summit-2019](https://basepar.com/firm/what-happened-at-the-base-enterprise-summit-2019) — `en`, 252 tokens, 0 env hits
8. [https://basepar.com/firm](https://basepar.com/firm) — `en`, 13 tokens, 0 env hits
9. [https://basepar.com/portfolio](https://basepar.com/portfolio) — `en`, 13 tokens, 0 env hits
10. [https://basepar.com/portfolio/without-security-transformation-there-is-no-digital-transformation](https://basepar.com/portfolio/without-security-transformation-there-is-no-digital-transformation) — `en`, 633 tokens, 1 env hits — keywords: `water`×1
11. [https://basepar.com/portfolio/powering-the-passion-economy](https://basepar.com/portfolio/powering-the-passion-economy) — `en`, 405 tokens, 0 env hits
12. [https://basepar.com/portfolio/next-generation-video-creation](https://basepar.com/portfolio/next-generation-video-creation) — `en`, 357 tokens, 0 env hits
13. [https://basepar.com/portfolio/democratizing-the-bloomberg-terminal](https://basepar.com/portfolio/democratizing-the-bloomberg-terminal) — `en`, 364 tokens, 0 env hits
14. [https://basepar.com/portfolio/disrupting-the-grocery-retail-market-by-building-a-grocery-retailer](https://basepar.com/portfolio/disrupting-the-grocery-retail-market-by-building-a-grocery-retailer) — `en`, 394 tokens, 0 env hits
15. [https://basepar.com/portfolio/predicting-engineering-fineness](https://basepar.com/portfolio/predicting-engineering-fineness) — `en`, 353 tokens, 1 env hits — keywords: `wasting`×1

## Env-word breakdown (matched, in original language)

- `water` × 1
- `wasting` × 1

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
