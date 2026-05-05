# Word Count Report: https://www.accelerasia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 21,064
- **env_word_count:** 48
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://accelerasia.com/](https://accelerasia.com/)

## Sources cited (pages crawled)

1. [https://accelerasia.com/](https://accelerasia.com/) — `en`, 407 tokens, 0 env hits
2. [https://accelerasia.com/company/about-us](https://accelerasia.com/company/about-us) — `en`, 398 tokens, 0 env hits
3. [https://accelerasia.com/services/sales-development](https://accelerasia.com/services/sales-development) — `en`, 310 tokens, 0 env hits
4. [https://accelerasia.com/services](https://accelerasia.com/services) — `en`, 847 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://accelerasia.com/company/accelerasia-ventures](https://accelerasia.com/company/accelerasia-ventures) — `en`, 298 tokens, 0 env hits
6. [https://accelerasia.com/company/our-team](https://accelerasia.com/company/our-team) — `en`, 2,202 tokens, 2 env hits — keywords: `energy`×1, `sustainability`×1
7. [https://accelerasia.com/services/market-assessment](https://accelerasia.com/services/market-assessment) — `en`, 405 tokens, 0 env hits
8. [https://accelerasia.com/services/enterprise-sales](https://accelerasia.com/services/enterprise-sales) — `en`, 558 tokens, 0 env hits
9. [https://accelerasia.com/news-views](https://accelerasia.com/news-views) — `en`, 793 tokens, 1 env hits — keywords: `air`×1
10. [https://accelerasia.com/2025/07/15](https://accelerasia.com/2025/07/15) — `en`, 407 tokens, 0 env hits
11. [https://accelerasia.com/clients](https://accelerasia.com/clients) — `en`, 6,609 tokens, 22 env hits — keywords: `waste`×6, `environment`×4, `wasted`×3, `air`×2, `environments`×2, `solar`×1, `sustainable`×1, `climate`×1, `energy`×1, `environmental`×1
12. [https://accelerasia.com/2025/07/23](https://accelerasia.com/2025/07/23) — `en`, 407 tokens, 0 env hits
13. [https://accelerasia.com/clients-2](https://accelerasia.com/clients-2) — `en`, 6,609 tokens, 22 env hits — keywords: `waste`×6, `environment`×4, `wasted`×3, `air`×2, `environments`×2, `solar`×1, `sustainable`×1, `climate`×1, `energy`×1, `environmental`×1
14. [https://accelerasia.com/2023/08/29](https://accelerasia.com/2023/08/29) — `en`, 407 tokens, 0 env hits
15. [https://accelerasia.com/2023/09/29](https://accelerasia.com/2023/09/29) — `en`, 407 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 12
- `environment` × 8
- `wasted` × 6
- `air` × 5
- `environments` × 4
- `sustainable` × 3
- `energy` × 3
- `solar` × 2
- `climate` × 2
- `environmental` × 2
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
