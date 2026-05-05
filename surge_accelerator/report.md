# Word Count Report: https://surge.peakxv.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,602
- **env_word_count:** 3
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `en` → [https://surge.peakxv.com/](https://surge.peakxv.com/)

## Sources cited (pages crawled)

1. [https://surge.peakxv.com/](https://surge.peakxv.com/) — `en`, 729 tokens, 0 env hits
2. [https://surge.peakxv.com/how-it-works](https://surge.peakxv.com/how-it-works) — `en`, 636 tokens, 0 env hits
3. [https://surge.peakxv.com/startups](https://surge.peakxv.com/startups) — `en`, 514 tokens, 2 env hits — keywords: `air`×2
4. [https://surge.peakxv.com/article/surge-11-reimagining-the-future](https://surge.peakxv.com/article/surge-11-reimagining-the-future) — `en`, 498 tokens, 0 env hits
5. [https://surge.peakxv.com/people?_people_categories=mentors](https://surge.peakxv.com/people?_people_categories=mentors) — `en`, 315 tokens, 0 env hits
6. [https://surge.peakxv.com/apply](https://surge.peakxv.com/apply) — `en`, 100 tokens, 0 env hits
7. [https://surge.peakxv.com/surge-perks](https://surge.peakxv.com/surge-perks) — `en`, 131 tokens, 0 env hits
8. [https://surge.peakxv.com/people](https://surge.peakxv.com/people) — `en`, 172 tokens, 0 env hits
9. [https://surge.peakxv.com/press](https://surge.peakxv.com/press) — `en`, 585 tokens, 0 env hits
10. [https://surge.peakxv.com/our-story](https://surge.peakxv.com/our-story) — `en`, 225 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://surge.peakxv.com/article/launching-the-surge-founder-starter-pack-company-building-essentials-for-early-stage-startups](https://surge.peakxv.com/article/launching-the-surge-founder-starter-pack-company-building-essentials-for-early-stage-startups) — `en`, 597 tokens, 0 env hits
12. [https://surge.peakxv.com/events/building-your-first-product-protoype](https://surge.peakxv.com/events/building-your-first-product-protoype) — `en`, 490 tokens, 0 env hits
13. [https://surge.peakxv.com/blog](https://surge.peakxv.com/blog) — `en`, 134 tokens, 0 env hits
14. [https://surge.peakxv.com/article/welcoming-surge-06](https://surge.peakxv.com/article/welcoming-surge-06) — `en`, 540 tokens, 0 env hits
15. [https://surge.peakxv.com/article/partnering-with-the-ict-and-education-ministries-to-support-indonesias-future-entrepreneurs](https://surge.peakxv.com/article/partnering-with-the-ict-and-education-ministries-to-support-indonesias-future-entrepreneurs) — `en`, 936 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 2
- `sustainable` × 1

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
