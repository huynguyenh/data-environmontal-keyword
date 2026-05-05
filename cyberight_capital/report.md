# Word Count Report: https://www.cyberight.capital

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,116
- **env_word_count:** 12
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://cyberight.capital/](https://cyberight.capital/)

## Sources cited (pages crawled)

1. [https://cyberight.capital/](https://cyberight.capital/) — `en`, 303 tokens, 0 env hits
2. [https://cyberight.capital/aboutus.html](https://cyberight.capital/aboutus.html) — `?`, 0 tokens, 0 env hits
3. [https://cyberight.capital/hi@cyberight.capital](https://cyberight.capital/hi@cyberight.capital) — `?`, 0 tokens, 0 env hits
4. [https://cyberight.capital/blog-article.html](https://cyberight.capital/blog-article.html) — `en`, 734 tokens, 6 env hits — keywords: `waters`×3, `air`×3
5. [https://cyberight.capital/about-1.html](https://cyberight.capital/about-1.html) — `en`, 217 tokens, 1 env hits — keywords: `air`×1
6. [https://cyberight.capital/about-2.html](https://cyberight.capital/about-2.html) — `?`, 0 tokens, 0 env hits
7. [https://cyberight.capital/index.html](https://cyberight.capital/index.html) — `en`, 303 tokens, 0 env hits
8. [https://cyberight.capital/cdn-cgi/l/email-protection](https://cyberight.capital/cdn-cgi/l/email-protection) — `?`, 0 tokens, 0 env hits
9. [https://cyberight.capital/services-1.html](https://cyberight.capital/services-1.html) — `en`, 312 tokens, 0 env hits
10. [https://cyberight.capital/services-2.html](https://cyberight.capital/services-2.html) — `en`, 299 tokens, 0 env hits
11. [https://cyberight.capital/home-1.html](https://cyberight.capital/home-1.html) — `en`, 528 tokens, 1 env hits — keywords: `natural`×1
12. [https://cyberight.capital/home-1-classic.html](https://cyberight.capital/home-1-classic.html) — `en`, 528 tokens, 1 env hits — keywords: `natural`×1
13. [https://cyberight.capital/home-2.html](https://cyberight.capital/home-2.html) — `?`, 0 tokens, 0 env hits
14. [https://cyberight.capital/home-3.html](https://cyberight.capital/home-3.html) — `en`, 587 tokens, 3 env hits — keywords: `air`×2, `natural`×1
15. [https://cyberight.capital/home-4.html](https://cyberight.capital/home-4.html) — `en`, 305 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 6
- `waters` × 3
- `natural` × 3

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
