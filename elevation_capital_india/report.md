# Word Count Report: https://www.elevationcapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,705
- **env_word_count:** 8
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://elevationcapital.com/](https://elevationcapital.com/)

## Sources cited (pages crawled)

1. [https://elevationcapital.com/](https://elevationcapital.com/) — `en`, 804 tokens, 0 env hits
2. [https://elevationcapital.com/ai-in-the-classroom-turning-two-sigma-gains-into-india-scale-impact](https://elevationcapital.com/ai-in-the-classroom-turning-two-sigma-gains-into-india-scale-impact) — `en`, 34 tokens, 0 env hits
3. [https://elevationcapital.com/comets-mission-to-rewrite-indias-sneaker-story](https://elevationcapital.com/comets-mission-to-rewrite-indias-sneaker-story) — `en`, 337 tokens, 0 env hits
4. [https://elevationcapital.com/five-hard-won-truths-about-building-ai-products-from-a-former-meta-llama-pm](https://elevationcapital.com/five-hard-won-truths-about-building-ai-products-from-a-former-meta-llama-pm) — `en`, 1,913 tokens, 0 env hits
5. [https://elevationcapital.com/perspectives/urban-company-ipo-day-zero-eleven-years-later-reflecting-on-journey](https://elevationcapital.com/perspectives/urban-company-ipo-day-zero-eleven-years-later-reflecting-on-journey) — `en`, 1,282 tokens, 0 env hits
6. [https://elevationcapital.com/fintech-and-financial-services](https://elevationcapital.com/fintech-and-financial-services) — `en`, 303 tokens, 0 env hits
7. [https://elevationcapital.com/perspectives](https://elevationcapital.com/perspectives) — `en`, 174 tokens, 0 env hits
8. [https://elevationcapital.com/team](https://elevationcapital.com/team) — `en`, 334 tokens, 0 env hits
9. [https://elevationcapital.com/enterprise-ai](https://elevationcapital.com/enterprise-ai) — `en`, 279 tokens, 0 env hits
10. [https://elevationcapital.com/perspectives?tag=](https://elevationcapital.com/perspectives?tag=) — `en`, 174 tokens, 0 env hits
11. [https://elevationcapital.com/healthcare](https://elevationcapital.com/healthcare) — `en`, 875 tokens, 0 env hits
12. [https://elevationcapital.com/consumer-tech](https://elevationcapital.com/consumer-tech) — `en`, 309 tokens, 0 env hits
13. [https://elevationcapital.com/founder-success](https://elevationcapital.com/founder-success) — `en`, 638 tokens, 0 env hits
14. [https://elevationcapital.com/perspectives/elevation-holdings-permanent-capital-for-generational-indian-companies](https://elevationcapital.com/perspectives/elevation-holdings-permanent-capital-for-generational-indian-companies) — `en`, 352 tokens, 0 env hits
15. [https://elevationcapital.com/portfolio](https://elevationcapital.com/portfolio) — `en`, 2,897 tokens, 8 env hits — keywords: `water`×2, `air`×1, `sustainability`×1, `solar`×1, `solarsquare`×1, `energy`×1, `natural`×1

## Env-word breakdown (matched, in original language)

- `water` × 2
- `air` × 1
- `sustainability` × 1
- `solar` × 1
- `solarsquare` × 1
- `energy` × 1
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
