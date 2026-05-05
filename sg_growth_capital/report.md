# Word Count Report: https://www.sggc.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,710
- **env_word_count:** 23
- **env_orientation_raw:** 0.40%

## Multi-language alternates declared by site

- `en` → [https://sggc.sg/](https://sggc.sg/)

## Sources cited (pages crawled)

1. [https://sggc.sg/](https://sggc.sg/) — `en`, 427 tokens, 0 env hits
2. [https://sggc.sg/about-us](https://sggc.sg/about-us) — `en`, 717 tokens, 9 env hits — keywords: `water`×5, `wastewater`×2, `sustainable`×1, `sustainability`×1
3. [https://sggc.sg/our-people](https://sggc.sg/our-people) — `en`, 91 tokens, 0 env hits
4. [https://sggc.sg/news-amp-insights/addepar-expands-in-singapore-as-apac-demands-reshape-data-and-ai-workflows](https://sggc.sg/news-amp-insights/addepar-expands-in-singapore-as-apac-demands-reshape-data-and-ai-workflows) — `en`, 1,237 tokens, 4 env hits — keywords: `environment`×2, `environments`×2
5. [https://sggc.sg/news-and-resources](https://sggc.sg/news-and-resources) — `en`, 367 tokens, 0 env hits
6. [https://sggc.sg/news-amp-insights/thai-ai-startup-amity-announces-us100-million-series-d-funding-round-launches-rd-centre-in-singapore](https://sggc.sg/news-amp-insights/thai-ai-startup-amity-announces-us100-million-series-d-funding-round-launches-rd-centre-in-singapore) — `en`, 1,279 tokens, 1 env hits — keywords: `energy`×1
7. [https://sggc.sg/esg?ref=footer](https://sggc.sg/esg?ref=footer) — `?`, 0 tokens, 0 env hits
8. [https://sggc.sg/content/about-us?ref=footer](https://sggc.sg/content/about-us?ref=footer) — `en`, 717 tokens, 9 env hits — keywords: `water`×5, `wastewater`×2, `sustainable`×1, `sustainability`×1
9. [https://sggc.sg/news-amp-insights/southeast-asian-startups-total-funding-surges-110-percent-year-on-year-to-2-8b-in-q1-tracxn](https://sggc.sg/news-amp-insights/southeast-asian-startups-total-funding-surges-110-percent-year-on-year-to-2-8b-in-q1-tracxn) — `en`, 875 tokens, 0 env hits
10. [https://sggc.sg/opinion-features?ref=footer](https://sggc.sg/opinion-features?ref=footer) — `?`, 0 tokens, 0 env hits
11. [https://sggc.sg/search](https://sggc.sg/search) — `?`, 0 tokens, 0 env hits
12. [https://sggc.sg/global?ref=logo](https://sggc.sg/global?ref=logo) — `unknown`, 0 tokens, 0 env hits
13. [https://sggc.sg/international/asean](https://sggc.sg/international/asean) — `?`, 0 tokens, 0 env hits
14. [https://sggc.sg/pulse/article/8786501?ref=pulse-article-top](https://sggc.sg/pulse/article/8786501?ref=pulse-article-top) — `?`, 0 tokens, 0 env hits
15. [https://sggc.sg/zh-hans/international/asean/thai-ai-startup-amity-announces-us100-million-series-d-funding-round-launches-rd-centre-singapore?ref=article-sc](https://sggc.sg/zh-hans/international/asean/thai-ai-startup-amity-announces-us100-million-series-d-funding-round-launches-rd-centre-singapore?ref=article-sc) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 10
- `wastewater` × 4
- `sustainable` × 2
- `sustainability` × 2
- `environment` × 2
- `environments` × 2
- `energy` × 1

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
