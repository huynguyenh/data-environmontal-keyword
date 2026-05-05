# Word Count Report: https://www.t3each.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,173
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://t3each.com/](https://t3each.com/)

## Sources cited (pages crawled)

1. [https://t3each.com/](https://t3each.com/) — `en`, 391 tokens, 0 env hits
2. [https://t3each.com/about](https://t3each.com/about) — `en`, 75 tokens, 0 env hits
3. [https://t3each.com/product-page/study-guide-balancing-life-s-demands](https://t3each.com/product-page/study-guide-balancing-life-s-demands) — `en`, 347 tokens, 0 env hits
4. [https://t3each.com/product-page/study-guide-experiencing-god-s-dream-for-your-marriage-1](https://t3each.com/product-page/study-guide-experiencing-god-s-dream-for-your-marriage-1) — `en`, 447 tokens, 0 env hits
5. [https://t3each.com/product-page/good-to-great-in-god-s-eyes-1](https://t3each.com/product-page/good-to-great-in-god-s-eyes-1) — `en`, 283 tokens, 0 env hits
6. [https://t3each.com/product-page/study-guide-invisible-war](https://t3each.com/product-page/study-guide-invisible-war) — `en`, 406 tokens, 0 env hits
7. [https://t3each.com/product-page/genius-of-generosity](https://t3each.com/product-page/genius-of-generosity) — `en`, 513 tokens, 0 env hits
8. [https://t3each.com/product-page/mylifeglider](https://t3each.com/product-page/mylifeglider) — `en`, 167 tokens, 0 env hits
9. [https://t3each.com/product-page/holy-ambition-1](https://t3each.com/product-page/holy-ambition-1) — `en`, 309 tokens, 0 env hits
10. [https://t3each.com/product-page/study-guide-true-spirituality](https://t3each.com/product-page/study-guide-true-spirituality) — `en`, 436 tokens, 0 env hits
11. [https://t3each.com/product-page/study-guide-experiencing-god-s-dream-for-your-marriage](https://t3each.com/product-page/study-guide-experiencing-god-s-dream-for-your-marriage) — `en`, 296 tokens, 0 env hits
12. [https://t3each.com/product-page/the-art-of-survival](https://t3each.com/product-page/the-art-of-survival) — `en`, 519 tokens, 0 env hits
13. [https://t3each.com/product-page/spiritual-simplicity](https://t3each.com/product-page/spiritual-simplicity) — `en`, 482 tokens, 0 env hits
14. [https://t3each.com/vacationstations](https://t3each.com/vacationstations) — `en`, 611 tokens, 0 env hits
15. [https://t3each.com/early-childhood](https://t3each.com/early-childhood) — `en`, 891 tokens, 2 env hits — keywords: `natural`×1, `environment`×1

## Env-word breakdown (matched, in original language)

- `natural` × 1
- `environment` × 1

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
