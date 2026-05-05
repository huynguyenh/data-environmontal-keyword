# Word Count Report: https://www.reefknotinvestments.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,330
- **env_word_count:** 70
- **env_orientation_raw:** 0.95%

## Multi-language alternates declared by site

- `en` → [https://reefknotinvestments.com/](https://reefknotinvestments.com/)

## Sources cited (pages crawled)

1. [https://reefknotinvestments.com/](https://reefknotinvestments.com/) — `en`, 1,287 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×2
2. [https://reefknotinvestments.com/about](https://reefknotinvestments.com/about) — `en`, 517 tokens, 1 env hits — keywords: `environment`×1
3. [https://reefknotinvestments.com/esg](https://reefknotinvestments.com/esg) — `en`, 652 tokens, 27 env hits — keywords: `sustainability`×7, `carbon`×4, `emissions`×4, `waste`×4, `environmental`×3, `sustainable`×3, `environmentally`×1, `environment`×1
4. [https://reefknotinvestments.com/insights](https://reefknotinvestments.com/insights) — `en`, 487 tokens, 8 env hits — keywords: `sustainable`×3, `sustainability`×3, `environment`×2
5. [https://reefknotinvestments.com/cn](https://reefknotinvestments.com/cn) — `zh-cn`, 129 tokens, 0 env hits
6. [https://reefknotinvestments.com/cn/esg](https://reefknotinvestments.com/cn/esg) — `zh-cn`, 34 tokens, 0 env hits
7. [https://reefknotinvestments.com/portfolio](https://reefknotinvestments.com/portfolio) — `en`, 1,249 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://reefknotinvestments.com/ecosystem/nexst](https://reefknotinvestments.com/ecosystem/nexst) — `en`, 383 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://reefknotinvestments.com/ecosystem](https://reefknotinvestments.com/ecosystem) — `en`, 460 tokens, 0 env hits
10. [https://reefknotinvestments.com/staging/insights](https://reefknotinvestments.com/staging/insights) — `?`, 0 tokens, 0 env hits
11. [https://reefknotinvestments.com/sitemap.html](https://reefknotinvestments.com/sitemap.html) — `en`, 115 tokens, 0 env hits
12. [https://reefknotinvestments.com/staging/portfolio](https://reefknotinvestments.com/staging/portfolio) — `en`, 1,252 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://reefknotinvestments.com/staging/about](https://reefknotinvestments.com/staging/about) — `?`, 0 tokens, 0 env hits
14. [https://reefknotinvestments.com/staging/esg](https://reefknotinvestments.com/staging/esg) — `en`, 655 tokens, 27 env hits — keywords: `sustainability`×7, `carbon`×4, `emissions`×4, `waste`×4, `environmental`×3, `sustainable`×3, `environmentally`×1, `environment`×1
15. [https://reefknotinvestments.com/cn/投资案例](https://reefknotinvestments.com/cn/投资案例) — `zh-cn`, 110 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 19
- `sustainable` × 14
- `carbon` × 8
- `emissions` × 8
- `waste` × 8
- `environmental` × 6
- `environment` × 5
- `environmentally` × 2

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
