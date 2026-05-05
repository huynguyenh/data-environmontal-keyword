# Word Count Report: https://www.ethaum.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,012
- **env_word_count:** 8
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://ethaum.com/](https://ethaum.com/)

## Sources cited (pages crawled)

1. [https://ethaum.com/](https://ethaum.com/) — `en`, 1,780 tokens, 4 env hits — keywords: `wasting`×2, `waste`×1, `sustainability`×1
2. [https://ethaum.com/f6s.com](https://ethaum.com/f6s.com) — `?`, 0 tokens, 0 env hits
3. [https://ethaum.com/events](https://ethaum.com/events) — `en`, 69 tokens, 0 env hits
4. [https://ethaum.com/ethaum-venture-partners-startup-summary](https://ethaum.com/ethaum-venture-partners-startup-summary) — `en`, 2,467 tokens, 4 env hits — keywords: `energy`×3, `waste`×1
5. [https://ethaum.com/2014/07/01/standard-blog-post](https://ethaum.com/2014/07/01/standard-blog-post) — `en`, 425 tokens, 0 env hits
6. [https://ethaum.com/2014/07/02/1914-translation-by-h-rackham-2](https://ethaum.com/2014/07/02/1914-translation-by-h-rackham-2) — `en`, 431 tokens, 0 env hits
7. [https://ethaum.com/2014/07/03/video-post-test](https://ethaum.com/2014/07/03/video-post-test) — `en`, 193 tokens, 0 env hits
8. [https://ethaum.com/2014/07/04/1914-translation-by-h-rackham](https://ethaum.com/2014/07/04/1914-translation-by-h-rackham) — `en`, 343 tokens, 0 env hits
9. [https://ethaum.com/2014/07/04/gallery-post](https://ethaum.com/2014/07/04/gallery-post) — `en`, 443 tokens, 0 env hits
10. [https://ethaum.com/2014/09/15/hello-world-2](https://ethaum.com/2014/09/15/hello-world-2) — `en`, 53 tokens, 0 env hits
11. [https://ethaum.com/2020/07/19/hello-world](https://ethaum.com/2020/07/19/hello-world) — `en`, 53 tokens, 0 env hits
12. [https://ethaum.com/404-page](https://ethaum.com/404-page) — `de`, 5 tokens, 0 env hits
13. [https://ethaum.com/category/design](https://ethaum.com/category/design) — `en`, 203 tokens, 0 env hits
14. [https://ethaum.com/category/photography](https://ethaum.com/category/photography) — `en`, 397 tokens, 0 env hits
15. [https://ethaum.com/category/uncategorized](https://ethaum.com/category/uncategorized) — `en`, 150 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 3
- `waste` × 2
- `wasting` × 2
- `sustainability` × 1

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
