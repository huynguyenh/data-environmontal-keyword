# Word Count Report: https://www.blinkco.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, ar (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,341
- **env_word_count:** 7
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://www.blinkco.io/](https://www.blinkco.io/)
- `ar` → [https://www.blinkco.io/ar/](https://www.blinkco.io/ar/)

## Sources cited (pages crawled)

1. [https://blinkco.io/](https://blinkco.io/) — `en`, 351 tokens, 0 env hits
2. [https://blinkco.io/about-us](https://blinkco.io/about-us) — `en`, 640 tokens, 0 env hits
3. [https://blinkco.io/glossary/three-misconceptions-restaurant-franchisors-have-about-selecting-pr-agencies](https://blinkco.io/glossary/three-misconceptions-restaurant-franchisors-have-about-selecting-pr-agencies) — `en`, 439 tokens, 0 env hits
4. [https://blinkco.io/glossary/5-things-that-customers-wont-tell-you-about-your-food-ordering-app](https://blinkco.io/glossary/5-things-that-customers-wont-tell-you-about-your-food-ordering-app) — `en`, 464 tokens, 0 env hits
5. [https://blinkco.io/glossary/5-things-to-know-about-restaurant-franchises](https://blinkco.io/glossary/5-things-to-know-about-restaurant-franchises) — `en`, 369 tokens, 1 env hits — keywords: `natural`×1
6. [https://blinkco.io/glossary/automated-kitchens-what-to-know-about-this-new-trend-in-2022](https://blinkco.io/glossary/automated-kitchens-what-to-know-about-this-new-trend-in-2022) — `en`, 428 tokens, 0 env hits
7. [https://blinkco.io/glossary/what-restaurants-need-to-know-about-agile-marketing](https://blinkco.io/glossary/what-restaurants-need-to-know-about-agile-marketing) — `en`, 351 tokens, 0 env hits
8. [https://blinkco.io/glossary/what-you-need-to-know-about-starting-a-pop-up-restaurant](https://blinkco.io/glossary/what-you-need-to-know-about-starting-a-pop-up-restaurant) — `en`, 372 tokens, 0 env hits
9. [https://blinkco.io/glossary/word-of-mouth-marketing-how-restaurants-get-people-talking-about-them](https://blinkco.io/glossary/word-of-mouth-marketing-how-restaurants-get-people-talking-about-them) — `en`, 483 tokens, 0 env hits
10. [https://blinkco.io/glossary/gluten-free-marketing-campaigns-what-you-can-do-to-make-more-of-an-impact](https://blinkco.io/glossary/gluten-free-marketing-campaigns-what-you-can-do-to-make-more-of-an-impact) — `en`, 771 tokens, 0 env hits
11. [https://blinkco.io/glossary/trends-that-will-impact-the-restaurant-industry](https://blinkco.io/glossary/trends-that-will-impact-the-restaurant-industry) — `en`, 424 tokens, 6 env hits — keywords: `climate`×2, `environment`×2, `environmental`×1, `sustainability`×1
12. [https://blinkco.io/alternative-orderem](https://blinkco.io/alternative-orderem) — `en`, 630 tokens, 0 env hits
13. [https://blinkco.io/blink-for-restaurants](https://blinkco.io/blink-for-restaurants) — `en`, 861 tokens, 0 env hits
14. [https://blinkco.io/our-integrations](https://blinkco.io/our-integrations) — `en`, 545 tokens, 0 env hits
15. [https://blinkco.io/release-notes](https://blinkco.io/release-notes) — `en`, 213 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 2
- `environment` × 2
- `natural` × 1
- `environmental` × 1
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
