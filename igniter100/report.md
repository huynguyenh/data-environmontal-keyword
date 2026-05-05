# Word Count Report: https://igniter100.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,041
- **env_word_count:** 3
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://igniter100.com/](https://igniter100.com/)

## Sources cited (pages crawled)

1. [https://igniter100.com/](https://igniter100.com/) — `en`, 381 tokens, 0 env hits
2. [https://igniter100.com/about-us](https://igniter100.com/about-us) — `en`, 234 tokens, 3 env hits — keywords: `environment`×2, `sustainable`×1
3. [https://igniter100.com/services](https://igniter100.com/services) — `en`, 146 tokens, 0 env hits
4. [https://igniter100.com/igniter-blog](https://igniter100.com/igniter-blog) — `en`, 37 tokens, 0 env hits
5. [https://igniter100.com/apply-now](https://igniter100.com/apply-now) — `en`, 6 tokens, 0 env hits
6. [https://igniter100.com/our-portfolio](https://igniter100.com/our-portfolio) — `en`, 112 tokens, 0 env hits
7. [https://igniter100.com/how-to-find-best-software-development-agency-in-the-uk](https://igniter100.com/how-to-find-best-software-development-agency-in-the-uk) — `en`, 610 tokens, 0 env hits
8. [https://igniter100.com/news-heading](https://igniter100.com/news-heading) — `en`, 503 tokens, 0 env hits
9. [https://igniter100.com/benefits-of-outsourcing-it-department](https://igniter100.com/benefits-of-outsourcing-it-department) — `en`, 556 tokens, 0 env hits
10. [https://igniter100.com/services1](https://igniter100.com/services1) — `en`, 136 tokens, 0 env hits
11. [https://igniter100.com/experienced-entrepreneurs-and-advisors](https://igniter100.com/experienced-entrepreneurs-and-advisors) — `en`, 59 tokens, 0 env hits
12. [https://igniter100.com/post-2](https://igniter100.com/post-2) — `en`, 67 tokens, 0 env hits
13. [https://igniter100.com/post-3](https://igniter100.com/post-3) — `en`, 71 tokens, 0 env hits
14. [https://igniter100.com/consolidated-accounting-and-finance-team](https://igniter100.com/consolidated-accounting-and-finance-team) — `en`, 63 tokens, 0 env hits
15. [https://igniter100.com/expert-guidance-and-mentorship](https://igniter100.com/expert-guidance-and-mentorship) — `en`, 60 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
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
