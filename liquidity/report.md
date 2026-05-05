# Word Count Report: https://www.liquidity.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,829
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://liquidity.com/](https://liquidity.com/)

## Sources cited (pages crawled)

1. [https://liquidity.com/](https://liquidity.com/) — `en`, 648 tokens, 0 env hits
2. [https://liquidity.com/who-we-are](https://liquidity.com/who-we-are) — `en`, 1,473 tokens, 0 env hits
3. [https://liquidity.com/what-we-do/private-credit](https://liquidity.com/what-we-do/private-credit) — `en`, 913 tokens, 0 env hits
4. [https://liquidity.com/what-we-do/capital-formation](https://liquidity.com/what-we-do/capital-formation) — `en`, 552 tokens, 0 env hits
5. [https://liquidity.com/portfolio](https://liquidity.com/portfolio) — `en`, 1,223 tokens, 2 env hits — keywords: `water`×1, `waste`×1
6. [https://liquidity.com/news-insights](https://liquidity.com/news-insights) — `en`, 69 tokens, 0 env hits
7. [https://liquidity.com/learning/business-financing-for-technology-companies](https://liquidity.com/learning/business-financing-for-technology-companies) — `en`, 107 tokens, 0 env hits
8. [https://liquidity.com/learning/debt-experts-for-technology-businesses](https://liquidity.com/learning/debt-experts-for-technology-businesses) — `en`, 106 tokens, 0 env hits
9. [https://liquidity.com/learning/debt-finance-to-technology-companies](https://liquidity.com/learning/debt-finance-to-technology-companies) — `en`, 108 tokens, 0 env hits
10. [https://liquidity.com/learning/debt-financing-solution](https://liquidity.com/learning/debt-financing-solution) — `en`, 103 tokens, 0 env hits
11. [https://liquidity.com/learning/debt-financing-solutions](https://liquidity.com/learning/debt-financing-solutions) — `en`, 103 tokens, 0 env hits
12. [https://liquidity.com/learning/debt-funding-to-growth-stage-technology-enabled-companies](https://liquidity.com/learning/debt-funding-to-growth-stage-technology-enabled-companies) — `en`, 112 tokens, 0 env hits
13. [https://liquidity.com/learning/financial-technology-financing](https://liquidity.com/learning/financial-technology-financing) — `en`, 103 tokens, 0 env hits
14. [https://liquidity.com/learning/financing-for-high-growth-technology-companies](https://liquidity.com/learning/financing-for-high-growth-technology-companies) — `en`, 106 tokens, 0 env hits
15. [https://liquidity.com/learning/fintech-lending-solutions](https://liquidity.com/learning/fintech-lending-solutions) — `en`, 103 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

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
