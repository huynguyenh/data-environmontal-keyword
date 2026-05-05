# Word Count Report: https://www.frazierhealthcare.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 41,818
- **env_word_count:** 30
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://frazierhealthcare.com/](https://frazierhealthcare.com/)

## Sources cited (pages crawled)

1. [https://frazierhealthcare.com/](https://frazierhealthcare.com/) — `en`, 69 tokens, 0 env hits
2. [https://frazierhealthcare.com/responsibility](https://frazierhealthcare.com/responsibility) — `en`, 557 tokens, 6 env hits — keywords: `environmentally`×2, `environment`×1, `sustainable`×1, `environmental`×1, `sustainability`×1
3. [https://frazierhealthcare.com/frazier-esg-policy-letter-may-2025](https://frazierhealthcare.com/frazier-esg-policy-letter-may-2025) — `?`, 0 tokens, 0 env hits
4. [https://frazierhealthcare.com/home](https://frazierhealthcare.com/home) — `en`, 4,280 tokens, 2 env hits — keywords: `environmental`×2
5. [https://frazierhealthcare.com/approach](https://frazierhealthcare.com/approach) — `en`, 2,089 tokens, 3 env hits — keywords: `sustainability`×1, `environmental`×1, `sustainable`×1
6. [https://frazierhealthcare.com/news](https://frazierhealthcare.com/news) — `en`, 225 tokens, 0 env hits
7. [https://frazierhealthcare.com/investment-professionals](https://frazierhealthcare.com/investment-professionals) — `en`, 4,121 tokens, 2 env hits — keywords: `environmental`×2
8. [https://frazierhealthcare.com/portfolio](https://frazierhealthcare.com/portfolio) — `en`, 11,049 tokens, 8 env hits — keywords: `water`×2, `sustainable`×2, `watertown`×2, `environment`×2
9. [https://frazierhealthcare.com/our-team](https://frazierhealthcare.com/our-team) — `en`, 18,768 tokens, 9 env hits — keywords: `environmental`×4, `sustainable`×1, `waste`×1, `sustainability`×1, `natural`×1, `environments`×1
10. [https://frazierhealthcare.com/category/news](https://frazierhealthcare.com/category/news) — `mixed`, 183 tokens, 0 env hits
11. [https://frazierhealthcare.com/news-3](https://frazierhealthcare.com/news-3) — `en`, 155 tokens, 0 env hits
12. [https://frazierhealthcare.com/news-2](https://frazierhealthcare.com/news-2) — `en`, 149 tokens, 0 env hits
13. [https://frazierhealthcare.com/news-1](https://frazierhealthcare.com/news-1) — `mixed`, 128 tokens, 0 env hits
14. [https://frazierhealthcare.com/category/uncategorized](https://frazierhealthcare.com/category/uncategorized) — `en`, 10 tokens, 0 env hits
15. [https://frazierhealthcare.com/tag/home-hero](https://frazierhealthcare.com/tag/home-hero) — `en`, 35 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 10
- `sustainable` × 5
- `environment` × 3
- `sustainability` × 3
- `environmentally` × 2
- `water` × 2
- `watertown` × 2
- `waste` × 1
- `natural` × 1
- `environments` × 1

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
