# Word Count Report: https://www.5x.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,559
- **env_word_count:** 29
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://5x.co/](https://5x.co/)

## Sources cited (pages crawled)

1. [https://5x.co/](https://5x.co/) — `en`, 1,677 tokens, 5 env hits — keywords: `natural`×3, `environments`×1, `waste`×1
2. [https://5x.co/about](https://5x.co/about) — `en`, 389 tokens, 1 env hits — keywords: `recharge`×1
3. [https://5x.co/blogs/data-analytics-roi-how-to-measure-the-business-impact-of-analytics](https://5x.co/blogs/data-analytics-roi-how-to-measure-the-business-impact-of-analytics) — `en`, 2,651 tokens, 4 env hits — keywords: `wasted`×1, `wasting`×1, `waste`×1, `natural`×1
4. [https://5x.co/blogs/how-data-quality-impacts-your-business](https://5x.co/blogs/how-data-quality-impacts-your-business) — `en`, 2,329 tokens, 4 env hits — keywords: `waste`×2, `sustainable`×1, `wasted`×1
5. [https://5x.co/youtube-videos/predictions-about-the-future-of-business](https://5x.co/youtube-videos/predictions-about-the-future-of-business) — `en`, 142 tokens, 0 env hits
6. [https://5x.co/youtube-videos/staying-focused-your-mission-statement-and-north-star](https://5x.co/youtube-videos/staying-focused-your-mission-statement-and-north-star) — `en`, 143 tokens, 0 env hits
7. [https://5x.co/podcast/mission-matters-business-with-adam-torres](https://5x.co/podcast/mission-matters-business-with-adam-torres) — `en`, 130 tokens, 0 env hits
8. [https://5x.co/episode/how-data-powers-oscar-healths-mission-to-transform-healthcare](https://5x.co/episode/how-data-powers-oscar-healths-mission-to-transform-healthcare) — `en`, 4,598 tokens, 0 env hits
9. [https://5x.co/blogs/open-source-data-platforms](https://5x.co/blogs/open-source-data-platforms) — `en`, 3,115 tokens, 1 env hits — keywords: `eroding`×1
10. [https://5x.co/blogs/data-platforms-vendor-lock-in](https://5x.co/blogs/data-platforms-vendor-lock-in) — `en`, 2,329 tokens, 1 env hits — keywords: `environment`×1
11. [https://5x.co/services](https://5x.co/services) — `en`, 625 tokens, 0 env hits
12. [https://5x.co/platform](https://5x.co/platform) — `en`, 1,270 tokens, 7 env hits — keywords: `environment`×3, `natural`×3, `waste`×1
13. [https://5x.co/blogs/scale-ai-in-organization](https://5x.co/blogs/scale-ai-in-organization) — `en`, 3,791 tokens, 4 env hits — keywords: `wasted`×1, `waste`×1, `environments`×1, `environment`×1
14. [https://5x.co/data-dialogues/modern-data-stack-a-decline-in-the-making](https://5x.co/data-dialogues/modern-data-stack-a-decline-in-the-making) — `en`, 1,171 tokens, 0 env hits
15. [https://5x.co/customer-stories](https://5x.co/customer-stories) — `en`, 199 tokens, 2 env hits — keywords: `waste`×2

## Env-word breakdown (matched, in original language)

- `waste` × 8
- `natural` × 7
- `environment` × 5
- `wasted` × 3
- `environments` × 2
- `recharge` × 1
- `wasting` × 1
- `sustainable` × 1
- `eroding` × 1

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
