# Word Count Report: https://www.turtleventure.studio

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,515
- **env_word_count:** 29
- **env_orientation_raw:** 0.45%

## Multi-language alternates declared by site

- `en` → [https://turtleventure.studio/](https://turtleventure.studio/)

## Sources cited (pages crawled)

1. [https://turtleventure.studio/](https://turtleventure.studio/) — `en`, 1,157 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://turtleventure.studio/sustainable-agriculture-transforming-bangladesh-into-an-agricultural-powerhouse](https://turtleventure.studio/sustainable-agriculture-transforming-bangladesh-into-an-agricultural-powerhouse) — `en`, 697 tokens, 19 env hits — keywords: `water`×9, `sustainable`×2, `sustainability`×1, `conservation`×1, `wastage`×1, `climate`×1, `fertilizers`×1, `air`×1, `environment`×1, `water-based`×1
3. [https://turtleventure.studio/about-us](https://turtleventure.studio/about-us) — `en`, 318 tokens, 0 env hits
4. [https://turtleventure.studio/portfolio-category/digital-platform](https://turtleventure.studio/portfolio-category/digital-platform) — `en`, 87 tokens, 0 env hits
5. [https://turtleventure.studio/how-venture-studios-foster-higher-long-term-success-rates-in-startups](https://turtleventure.studio/how-venture-studios-foster-higher-long-term-success-rates-in-startups) — `en`, 741 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
6. [https://turtleventure.studio/cowndown](https://turtleventure.studio/cowndown) — `en`, 22 tokens, 0 env hits
7. [https://turtleventure.studio/portfolio-category/insure-tech](https://turtleventure.studio/portfolio-category/insure-tech) — `en`, 87 tokens, 0 env hits
8. [https://turtleventure.studio/turtle-venture-studio-why-what-how](https://turtleventure.studio/turtle-venture-studio-why-what-how) — `en`, 1,001 tokens, 5 env hits — keywords: `sustainable`×4, `sustainability`×1
9. [https://turtleventure.studio/our-portfolio](https://turtleventure.studio/our-portfolio) — `en`, 152 tokens, 0 env hits
10. [https://turtleventure.studio/investment-case-study-chhaya-technologies-pte-ltd](https://turtleventure.studio/investment-case-study-chhaya-technologies-pte-ltd) — `en`, 1,244 tokens, 0 env hits
11. [https://turtleventure.studio/shop](https://turtleventure.studio/shop) — `en`, 38 tokens, 0 env hits
12. [https://turtleventure.studio/portfolio-category/fintech](https://turtleventure.studio/portfolio-category/fintech) — `en`, 84 tokens, 0 env hits
13. [https://turtleventure.studio/apply-now](https://turtleventure.studio/apply-now) — `en`, 25 tokens, 0 env hits
14. [https://turtleventure.studio/team](https://turtleventure.studio/team) — `en`, 410 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://turtleventure.studio/we-provide-an-end-to-end-ux-solution-that-covers](https://turtleventure.studio/we-provide-an-end-to-end-ux-solution-that-covers) — `en`, 452 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 10
- `water` × 9
- `sustainability` × 3
- `conservation` × 1
- `wastage` × 1
- `climate` × 1
- `fertilizers` × 1
- `air` × 1
- `environment` × 1
- `water-based` × 1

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
