# Word Count Report: https://www.workramen.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,580
- **env_word_count:** 2
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `en` → [https://workramen.com/](https://workramen.com/)

## Sources cited (pages crawled)

1. [https://workramen.com/](https://workramen.com/) — `en`, 1,101 tokens, 0 env hits
2. [https://workramen.com/about](https://workramen.com/about) — `en`, 332 tokens, 0 env hits
3. [https://workramen.com/use-cases/smes](https://workramen.com/use-cases/smes) — `en`, 496 tokens, 0 env hits
4. [https://workramen.com/use-cases/sales-team](https://workramen.com/use-cases/sales-team) — `en`, 494 tokens, 0 env hits
5. [https://workramen.com/use-cases/professional-services](https://workramen.com/use-cases/professional-services) — `en`, 499 tokens, 0 env hits
6. [https://workramen.com/features](https://workramen.com/features) — `en`, 471 tokens, 0 env hits
7. [https://workramen.com/use-cases/educational](https://workramen.com/use-cases/educational) — `en`, 504 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
8. [https://workramen.com/use-cases/freelancers](https://workramen.com/use-cases/freelancers) — `en`, 493 tokens, 0 env hits
9. [https://workramen.com/use-cases/startups](https://workramen.com/use-cases/startups) — `en`, 493 tokens, 0 env hits
10. [https://workramen.com/newpricing](https://workramen.com/newpricing) — `en`, 723 tokens, 0 env hits
11. [https://workramen.com/blogs](https://workramen.com/blogs) — `en`, 369 tokens, 0 env hits
12. [https://workramen.com/home-pages/home-v1](https://workramen.com/home-pages/home-v1) — `en`, 904 tokens, 0 env hits
13. [https://workramen.com/home-pages/blog-pages/blog-v3](https://workramen.com/home-pages/blog-pages/blog-v3) — `en`, 299 tokens, 0 env hits
14. [https://workramen.com/blog-post-categories/features](https://workramen.com/blog-post-categories/features) — `en`, 80 tokens, 0 env hits
15. [https://workramen.com/home-pages/features-pages/features-v1](https://workramen.com/home-pages/features-pages/features-v1) — `ca`, 322 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1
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
