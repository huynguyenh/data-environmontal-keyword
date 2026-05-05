# Word Count Report: https://www.sdta.org.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,254
- **env_word_count:** 88
- **env_orientation_raw:** 2.70%

## Multi-language alternates declared by site

- `en` → [https://sdta.org.sg/](https://sdta.org.sg/)

## Sources cited (pages crawled)

1. [https://sdta.org.sg/](https://sdta.org.sg/) — `en`, 146 tokens, 4 env hits — keywords: `sustainable`×3, `emissions`×1
2. [https://sdta.org.sg/about](https://sdta.org.sg/about) — `en`, 321 tokens, 6 env hits — keywords: `sustainability`×3, `sustainable`×2, `environment`×1
3. [https://sdta.org.sg/member-events/sustainable-innovation-asia-2025](https://sdta.org.sg/member-events/sustainable-innovation-asia-2025) — `en`, 92 tokens, 3 env hits — keywords: `sustainable`×3
4. [https://sdta.org.sg/member-events/impact-investing](https://sdta.org.sg/member-events/impact-investing) — `en`, 73 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://sdta.org.sg/aboutus](https://sdta.org.sg/aboutus) — `en`, 304 tokens, 5 env hits — keywords: `sustainable`×4, `waste`×1
6. [https://sdta.org.sg/international-relations-1](https://sdta.org.sg/international-relations-1) — `en`, 32 tokens, 0 env hits
7. [https://sdta.org.sg/sia](https://sdta.org.sg/sia) — `en`, 39 tokens, 2 env hits — keywords: `sustainable`×2
8. [https://sdta.org.sg/news](https://sdta.org.sg/news) — `en`, 115 tokens, 2 env hits — keywords: `sustainable`×2
9. [https://sdta.org.sg/sgecoloop](https://sdta.org.sg/sgecoloop) — `en`, 1,036 tokens, 53 env hits — keywords: `recycling`×19, `waste`×12, `sustainability`×4, `emissions`×3, `recycled`×3, `sustainable`×3, `recycle`×3, `water`×2, `environmentalinitiatives`×1, `climate`×1, `recyclables`×1, `eco-friendly`×1
10. [https://sdta.org.sg/our-approach](https://sdta.org.sg/our-approach) — `en`, 255 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://sdta.org.sg/our-vision](https://sdta.org.sg/our-vision) — `en`, 406 tokens, 2 env hits — keywords: `energy`×2
12. [https://sdta.org.sg/products](https://sdta.org.sg/products) — `en`, 146 tokens, 4 env hits — keywords: `sustainable`×3, `emissions`×1
13. [https://sdta.org.sg/articles](https://sdta.org.sg/articles) — `en`, 89 tokens, 1 env hits — keywords: `sustainability`×1
14. [https://sdta.org.sg/member-events](https://sdta.org.sg/member-events) — `en`, 96 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://sdta.org.sg/member-events/sg-eco-loop](https://sdta.org.sg/member-events/sg-eco-loop) — `en`, 104 tokens, 3 env hits — keywords: `recycling`×2, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 26
- `recycling` × 21
- `waste` × 13
- `sustainability` × 8
- `emissions` × 5
- `recycled` × 3
- `recycle` × 3
- `water` × 2
- `energy` × 2
- `environment` × 1
- `environmentalinitiatives` × 1
- `climate` × 1
- `recyclables` × 1
- `eco-friendly` × 1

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
