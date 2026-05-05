# Word Count Report: https://www.scangels.com.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,192
- **env_word_count:** 3
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://scangels.com.sg/](https://scangels.com.sg/)

## Sources cited (pages crawled)

1. [https://scangels.com.sg/](https://scangels.com.sg/) — `en`, 1,716 tokens, 3 env hits — keywords: `sustainable`×2, `environment`×1
2. [https://scangels.com.sg/about-us](https://scangels.com.sg/about-us) — `en`, 201 tokens, 0 env hits
3. [https://scangels.com.sg/2018/09/singapore-week-of-innovation-technology](https://scangels.com.sg/2018/09/singapore-week-of-innovation-technology) — `en`, 43 tokens, 0 env hits
4. [https://scangels.com.sg/2018/06/the-straits-times](https://scangels.com.sg/2018/06/the-straits-times) — `en`, 20 tokens, 0 env hits
5. [https://scangels.com.sg/2016/06/biotechin-asia](https://scangels.com.sg/2016/06/biotechin-asia) — `en`, 22 tokens, 0 env hits
6. [https://scangels.com.sg/2016/06/tech-in-asia](https://scangels.com.sg/2016/06/tech-in-asia) — `en`, 21 tokens, 0 env hits
7. [https://scangels.com.sg/2016/06/cnbc](https://scangels.com.sg/2016/06/cnbc) — `en`, 15 tokens, 0 env hits
8. [https://scangels.com.sg/2016/06/yahoo-finance](https://scangels.com.sg/2016/06/yahoo-finance) — `en`, 23 tokens, 0 env hits
9. [https://scangels.com.sg/2016/06/e27](https://scangels.com.sg/2016/06/e27) — `en`, 22 tokens, 0 env hits
10. [https://scangels.com.sg/2016/06/lianhe-zaobao](https://scangels.com.sg/2016/06/lianhe-zaobao) — `en`, 17 tokens, 0 env hits
11. [https://scangels.com.sg/2016/06/deal-street-asia](https://scangels.com.sg/2016/06/deal-street-asia) — `en`, 23 tokens, 0 env hits
12. [https://scangels.com.sg/2016/06/today-online-business](https://scangels.com.sg/2016/06/today-online-business) — `en`, 18 tokens, 0 env hits
13. [https://scangels.com.sg/2016/06/the-business-times](https://scangels.com.sg/2016/06/the-business-times) — `en`, 20 tokens, 0 env hits
14. [https://scangels.com.sg/2016/05/hello-world](https://scangels.com.sg/2016/05/hello-world) — `en`, 18 tokens, 0 env hits
15. [https://scangels.com.sg/2016/05/hello-world-2](https://scangels.com.sg/2016/05/hello-world-2) — `en`, 13 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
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
