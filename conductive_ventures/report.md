# Word Count Report: https://www.conductive.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en, ja (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,938
- **env_word_count:** 13
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://conductive.vc/](https://conductive.vc/)
- `ja` → [https://conductive.vc/ja/](https://conductive.vc/ja/)

## Sources cited (pages crawled)

1. [https://conductive.vc/](https://conductive.vc/) — `en`, 236 tokens, 0 env hits
2. [https://conductive.vc/our-approach](https://conductive.vc/our-approach) — `en`, 421 tokens, 2 env hits — keywords: `sustainable`×2
3. [https://conductive.vc/portfolio](https://conductive.vc/portfolio) — `en`, 1,068 tokens, 2 env hits — keywords: `energy-efficient`×1, `sustainable`×1
4. [https://conductive.vc/news-insights](https://conductive.vc/news-insights) — `en`, 1,153 tokens, 1 env hits — keywords: `energy`×1
5. [https://conductive.vc/team](https://conductive.vc/team) — `en`, 50 tokens, 0 env hits
6. [https://conductive.vc/ja](https://conductive.vc/ja) — `ja`, 142 tokens, 0 env hits
7. [https://conductive.vc/why-do-we-value-capital-efficiency](https://conductive.vc/why-do-we-value-capital-efficiency) — `en`, 2,321 tokens, 7 env hits — keywords: `preserve`×3, `sustainable`×2, `environment`×1, `preserves`×1
8. [https://conductive.vc/conductive-day-2025](https://conductive.vc/conductive-day-2025) — `en`, 691 tokens, 0 env hits
9. [https://conductive.vc/forte-closes-additional-725-million-in-funding-to-extend-its-lead-in-building-a-compliant-interoperable-blockchain-gaming-platform](https://conductive.vc/forte-closes-additional-725-million-in-funding-to-extend-its-lead-in-building-a-compliant-interoperable-blockchain-gaming-platform) — `en`, 208 tokens, 0 env hits
10. [https://conductive.vc/csc-generation-turns-ecommerce-sites-into-product-leasing](https://conductive.vc/csc-generation-turns-ecommerce-sites-into-product-leasing) — `en`, 56 tokens, 0 env hits
11. [https://conductive.vc/pet-grooming-software-company-moego-raises-24m-3](https://conductive.vc/pet-grooming-software-company-moego-raises-24m-3) — `en`, 7 tokens, 0 env hits
12. [https://conductive.vc/approach-map-dev](https://conductive.vc/approach-map-dev) — `en`, 56 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://conductive.vc/ja/our-approach](https://conductive.vc/ja/our-approach) — `ja`, 77 tokens, 0 env hits
14. [https://conductive.vc/our-approach-frontend](https://conductive.vc/our-approach-frontend) — `?`, 0 tokens, 0 env hits
15. [https://conductive.vc/conductive-ventures-secures-third-fund-to-support-non-traditional-founders](https://conductive.vc/conductive-ventures-secures-third-fund-to-support-non-traditional-founders) — `en`, 452 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `preserve` × 3
- `energy-efficient` × 1
- `energy` × 1
- `environment` × 1
- `preserves` × 1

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
