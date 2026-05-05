# Word Count Report: https://www.qapita.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,584
- **env_word_count:** 6
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://www.qapita.com/sg](https://www.qapita.com/sg)

## Sources cited (pages crawled)

1. [https://qapita.com/](https://qapita.com/) — `en`, 2,417 tokens, 0 env hits
2. [https://qapita.com/about](https://qapita.com/about) — `en`, 945 tokens, 0 env hits
3. [https://qapita.com/in/about](https://qapita.com/in/about) — `en`, 972 tokens, 0 env hits
4. [https://qapita.com/sg/about](https://qapita.com/sg/about) — `en`, 940 tokens, 0 env hits
5. [https://qapita.com/videos/expense-amortisation-fair-values](https://qapita.com/videos/expense-amortisation-fair-values) — `en`, 699 tokens, 2 env hits — keywords: `waterfall`×2
6. [https://qapita.com/in/videos/expense-amortisation-fair-values](https://qapita.com/in/videos/expense-amortisation-fair-values) — `en`, 727 tokens, 2 env hits — keywords: `waterfall`×2
7. [https://qapita.com/sg/videos/expense-amortisation-fair-values](https://qapita.com/sg/videos/expense-amortisation-fair-values) — `en`, 695 tokens, 2 env hits — keywords: `waterfall`×2
8. [https://qapita.com/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee](https://qapita.com/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee) — `en`, 512 tokens, 0 env hits
9. [https://qapita.com/in/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee](https://qapita.com/in/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee) — `en`, 540 tokens, 0 env hits
10. [https://qapita.com/sg/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee](https://qapita.com/sg/newsletter/covid-19-impact-on-esops-recommendations-for-the-compensation-committee) — `en`, 508 tokens, 0 env hits
11. [https://qapita.com/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study](https://qapita.com/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study) — `en`, 513 tokens, 0 env hits
12. [https://qapita.com/in/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study](https://qapita.com/in/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study) — `en`, 541 tokens, 0 env hits
13. [https://qapita.com/sg/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study](https://qapita.com/sg/newsletter/impact-of-covid-19-volatility-on-esop-fair-value-a-study) — `en`, 509 tokens, 0 env hits
14. [https://qapita.com/newsletter/rbis-new-circular-on-single-master-form-for-foreign-investment-reporting-impact-on-esop-reporting](https://qapita.com/newsletter/rbis-new-circular-on-single-master-form-for-foreign-investment-reporting-impact-on-esop-reporting) — `en`, 519 tokens, 0 env hits
15. [https://qapita.com/in/newsletter/rbis-new-circular-on-single-master-form-for-foreign-investment-reporting-impact-on-esop-reporting](https://qapita.com/in/newsletter/rbis-new-circular-on-single-master-form-for-foreign-investment-reporting-impact-on-esop-reporting) — `en`, 547 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waterfall` × 6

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
