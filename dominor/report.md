# Word Count Report: https://www.dominorllp.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,298
- **env_word_count:** 25
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://dominorllp.com/](https://dominorllp.com/)

## Sources cited (pages crawled)

1. [https://dominorllp.com/](https://dominorllp.com/) — `en`, 794 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
2. [https://dominorllp.com/about-us.html](https://dominorllp.com/about-us.html) — `en`, 582 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
3. [https://dominorllp.com/index.html](https://dominorllp.com/index.html) — `en`, 794 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
4. [https://dominorllp.com/blogs](https://dominorllp.com/blogs) — `en`, 171 tokens, 0 env hits
5. [https://dominorllp.com/media.html](https://dominorllp.com/media.html) — `en`, 90 tokens, 0 env hits
6. [https://dominorllp.com/blogs/all-blogs](https://dominorllp.com/blogs/all-blogs) — `en`, 363 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://dominorllp.com/blogs/blog-1](https://dominorllp.com/blogs/blog-1) — `en`, 864 tokens, 0 env hits
8. [https://dominorllp.com/blogs/blog-2](https://dominorllp.com/blogs/blog-2) — `en`, 712 tokens, 16 env hits — keywords: `sustainable`×5, `sustainability`×3, `eco-friendly`×3, `natural`×2, `pollutant`×1, `environment-friendly`×1, `recycled`×1
9. [https://dominorllp.com/blogs/blog-3](https://dominorllp.com/blogs/blog-3) — `en`, 434 tokens, 0 env hits
10. [https://dominorllp.com/blogs/blog-4](https://dominorllp.com/blogs/blog-4) — `en`, 681 tokens, 0 env hits
11. [https://dominorllp.com/blogs/blog-5](https://dominorllp.com/blogs/blog-5) — `en`, 601 tokens, 0 env hits
12. [https://dominorllp.com/blogs/blog-6](https://dominorllp.com/blogs/blog-6) — `en`, 612 tokens, 1 env hits — keywords: `eco-friendly`×1
13. [https://dominorllp.com/blogs/blog-7](https://dominorllp.com/blogs/blog-7) — `en`, 600 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 9
- `eco-friendly` × 4
- `energy` × 3
- `sustainability` × 3
- `natural` × 2
- `pollutant` × 1
- `environment-friendly` × 1
- `recycled` × 1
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
