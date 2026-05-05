# Word Count Report: https://ryalize.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,170
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://ryalize.com/](https://ryalize.com/)

## Sources cited (pages crawled)

1. [https://ryalize.com/](https://ryalize.com/) — `en`, 440 tokens, 0 env hits
2. [https://ryalize.com/about-us/index.html](https://ryalize.com/about-us/index.html) — `en`, 436 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
3. [https://ryalize.com/earned-wage-access/employee/index.html](https://ryalize.com/earned-wage-access/employee/index.html) — `en`, 555 tokens, 0 env hits
4. [https://ryalize.com/index.html](https://ryalize.com/index.html) — `en`, 440 tokens, 0 env hits
5. [https://ryalize.com/earned-wage-access/employer/index.html](https://ryalize.com/earned-wage-access/employer/index.html) — `en`, 806 tokens, 0 env hits
6. [https://ryalize.com/earned-wage-access/index.html](https://ryalize.com/earned-wage-access/index.html) — `en`, 559 tokens, 0 env hits
7. [https://ryalize.com/blog/index.html](https://ryalize.com/blog/index.html) — `en`, 194 tokens, 0 env hits
8. [https://ryalize.com/impact-of-earned-wage-access/index.html](https://ryalize.com/impact-of-earned-wage-access/index.html) — `en`, 528 tokens, 0 env hits
9. [https://ryalize.com/overcoming-financial-stress-strategies-and-solutions/index.html](https://ryalize.com/overcoming-financial-stress-strategies-and-solutions/index.html) — `en`, 688 tokens, 0 env hits
10. [https://ryalize.com/the-future-of-earned-wage-access-why-its-essential-for-employers/index.html](https://ryalize.com/the-future-of-earned-wage-access-why-its-essential-for-employers/index.html) — `en`, 564 tokens, 1 env hits — keywords: `environments`×1
11. [https://ryalize.com/why-do-banks-dont-usually-offer-microfinancing/index.html](https://ryalize.com/why-do-banks-dont-usually-offer-microfinancing/index.html) — `en`, 561 tokens, 0 env hits
12. [https://ryalize.com/how-earned-wage-access-alleviates-consumer-finance-issues/index.html](https://ryalize.com/how-earned-wage-access-alleviates-consumer-finance-issues/index.html) — `en`, 585 tokens, 0 env hits
13. [https://ryalize.com/menaitech-and-ryalize-sign-mou/index.html](https://ryalize.com/menaitech-and-ryalize-sign-mou/index.html) — `en`, 441 tokens, 0 env hits
14. [https://ryalize.com/earned-wage-access-breaking-the-pay-cycle/index.html](https://ryalize.com/earned-wage-access-breaking-the-pay-cycle/index.html) — `en`, 809 tokens, 0 env hits
15. [https://ryalize.com/founder-story/index.html](https://ryalize.com/founder-story/index.html) — `en`, 564 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 1
- `environment` × 1
- `environments` × 1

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
