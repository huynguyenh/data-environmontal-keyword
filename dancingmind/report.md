# Word Count Report: https://www.dancingmind.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,803
- **env_word_count:** 3
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://dancingmind.com/](https://dancingmind.com/)

## Sources cited (pages crawled)

1. [https://dancingmind.com/](https://dancingmind.com/) — `en`, 290 tokens, 0 env hits
2. [https://dancingmind.com/post/your-title-what-s-your-blog-about](https://dancingmind.com/post/your-title-what-s-your-blog-about) — `en`, 141 tokens, 0 env hits
3. [https://dancingmind.com/about-2](https://dancingmind.com/about-2) — `en`, 101 tokens, 0 env hits
4. [https://dancingmind.com/about-me](https://dancingmind.com/about-me) — `en`, 112 tokens, 0 env hits
5. [https://dancingmind.com/services](https://dancingmind.com/services) — `en`, 234 tokens, 1 env hits — keywords: `environment`×1
6. [https://dancingmind.com/copy-of-solutions](https://dancingmind.com/copy-of-solutions) — `en`, 439 tokens, 0 env hits
7. [https://dancingmind.com/post/skillsfuture-skills-learning-festival-2025](https://dancingmind.com/post/skillsfuture-skills-learning-festival-2025) — `en`, 108 tokens, 0 env hits
8. [https://dancingmind.com/testimonials](https://dancingmind.com/testimonials) — `en`, 308 tokens, 0 env hits
9. [https://dancingmind.com/post/dancingmind-s-2025-events](https://dancingmind.com/post/dancingmind-s-2025-events) — `en`, 393 tokens, 0 env hits
10. [https://dancingmind.com/blog](https://dancingmind.com/blog) — `en`, 141 tokens, 1 env hits — keywords: `energy`×1
11. [https://dancingmind.com/post/dancingmind-is-now-imda-s-partner](https://dancingmind.com/post/dancingmind-is-now-imda-s-partner) — `en`, 142 tokens, 0 env hits
12. [https://dancingmind.com/post/play-inclusive-2024](https://dancingmind.com/post/play-inclusive-2024) — `en`, 78 tokens, 1 env hits — keywords: `energy`×1
13. [https://dancingmind.com/post/dancingmind-2023-newsletter](https://dancingmind.com/post/dancingmind-2023-newsletter) — `en`, 27 tokens, 0 env hits
14. [https://dancingmind.com/deprecated-content](https://dancingmind.com/deprecated-content) — `en`, 289 tokens, 0 env hits
15. [https://dancingmind.com/items](https://dancingmind.com/items) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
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
