# Word Count Report: https://www.ellerstoncapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,537
- **env_word_count:** 16
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://ellerstoncapital.com/](https://ellerstoncapital.com/)

## Sources cited (pages crawled)

1. [https://ellerstoncapital.com/](https://ellerstoncapital.com/) — `en`, 347 tokens, 0 env hits
2. [https://ellerstoncapital.com/funds/morphic-ethical-equities-fund](https://ellerstoncapital.com/funds/morphic-ethical-equities-fund) — `en`, 1,005 tokens, 2 env hits — keywords: `environment`×1, `environmental`×1
3. [https://ellerstoncapital.com/about](https://ellerstoncapital.com/about) — `en`, 416 tokens, 0 env hits
4. [https://ellerstoncapital.com/blog-category?category=morphic-ethical-equities-fund](https://ellerstoncapital.com/blog-category?category=morphic-ethical-equities-fund) — `en`, 254 tokens, 1 env hits — keywords: `waste`×1
5. [https://ellerstoncapital.com/blog-category/page/2?category=morphic-ethical-equities-fund](https://ellerstoncapital.com/blog-category/page/2?category=morphic-ethical-equities-fund) — `en`, 245 tokens, 2 env hits — keywords: `solarcoaster`×1, `energy`×1
6. [https://ellerstoncapital.com/blog-category/page/3?category=morphic-ethical-equities-fund](https://ellerstoncapital.com/blog-category/page/3?category=morphic-ethical-equities-fund) — `en`, 264 tokens, 2 env hits — keywords: `sustainable`×2
7. [https://ellerstoncapital.com/blog-category/page/4?category=morphic-ethical-equities-fund](https://ellerstoncapital.com/blog-category/page/4?category=morphic-ethical-equities-fund) — `en`, 79 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://ellerstoncapital.com/blog-category/page/1?category=morphic-ethical-equities-fund](https://ellerstoncapital.com/blog-category/page/1?category=morphic-ethical-equities-fund) — `en`, 254 tokens, 1 env hits — keywords: `waste`×1
9. [https://ellerstoncapital.com/funds/ellerston-asia-growth-fund](https://ellerstoncapital.com/funds/ellerston-asia-growth-fund) — `en`, 3,049 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
10. [https://ellerstoncapital.com/funds/global-mid-small-cap-fund](https://ellerstoncapital.com/funds/global-mid-small-cap-fund) — `en`, 2,206 tokens, 0 env hits
11. [https://ellerstoncapital.com/funds/ellerston-industrial-growth](https://ellerstoncapital.com/funds/ellerston-industrial-growth) — `en`, 794 tokens, 5 env hits — keywords: `energy`×4, `environmentally`×1
12. [https://ellerstoncapital.com/funds/australian-micro-cap-fund](https://ellerstoncapital.com/funds/australian-micro-cap-fund) — `en`, 1,873 tokens, 0 env hits
13. [https://ellerstoncapital.com/news-insights](https://ellerstoncapital.com/news-insights) — `en`, 228 tokens, 0 env hits
14. [https://ellerstoncapital.com/funds/ventures](https://ellerstoncapital.com/funds/ventures) — `en`, 246 tokens, 0 env hits
15. [https://ellerstoncapital.com/funds/ellerston-pre-ipo-fund](https://ellerstoncapital.com/funds/ellerston-pre-ipo-fund) — `en`, 1,277 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainable` × 3
- `waste` × 2
- `environment` × 1
- `environmental` × 1
- `solarcoaster` × 1
- `sustainability` × 1
- `environmentally` × 1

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
