# Word Count Report: https://www.k2global.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,797
- **env_word_count:** 12
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://k2global.co/](https://k2global.co/)

## Sources cited (pages crawled)

1. [https://k2global.co/](https://k2global.co/) — `en`, 273 tokens, 0 env hits
2. [https://k2global.co/about-team](https://k2global.co/about-team) — `en`, 218 tokens, 0 env hits
3. [https://k2global.co/about-us](https://k2global.co/about-us) — `en`, 273 tokens, 0 env hits
4. [https://k2global.co/news-updates](https://k2global.co/news-updates) — `en`, 2,236 tokens, 0 env hits
5. [https://k2global.co/portfolio](https://k2global.co/portfolio) — `en`, 3,681 tokens, 10 env hits — keywords: `sustainable`×4, `sustainability`×2, `environmental`×2, `climate`×2
6. [https://k2global.co/?page_id=804](https://k2global.co/?page_id=804) — `en`, 2,236 tokens, 0 env hits
7. [https://k2global.co/how-we-invest](https://k2global.co/how-we-invest) — `en`, 101 tokens, 0 env hits
8. [https://k2global.co/k2-global-closes-183-million-fund](https://k2global.co/k2-global-closes-183-million-fund) — `en`, 218 tokens, 0 env hits
9. [https://k2global.co/whats-behind-asian-tycoons-growing-appetite-for-tech-startups%ef%bf%bc](https://k2global.co/whats-behind-asian-tycoons-growing-appetite-for-tech-startups%ef%bf%bc) — `?`, 0 tokens, 0 env hits
10. [https://k2global.co/venture-firm-k2-to-seek-200-million-after-backing-uber-spotify](https://k2global.co/venture-firm-k2-to-seek-200-million-after-backing-uber-spotify) — `?`, 0 tokens, 0 env hits
11. [https://k2global.co/how-this-singapore-based-investor-bought-into-uber-spotify-alibaba-and-other-tech-giants%ef%bf%bc](https://k2global.co/how-this-singapore-based-investor-bought-into-uber-spotify-alibaba-and-other-tech-giants%ef%bf%bc) — `en`, 8 tokens, 0 env hits
12. [https://k2global.co/rich-asian-clans-are-pouring-money-into-technology-startups](https://k2global.co/rich-asian-clans-are-pouring-money-into-technology-startups) — `?`, 0 tokens, 0 env hits
13. [https://k2global.co/turtletree-labs-worlds-first-company-producing-milk-from-cells-secures-pre-seed-funding](https://k2global.co/turtletree-labs-worlds-first-company-producing-milk-from-cells-secures-pre-seed-funding) — `en`, 553 tokens, 2 env hits — keywords: `natural`×1, `sustainability`×1
14. [https://k2global.co/news-releases/general-business-latest-news/environmental-social-governance-list](https://k2global.co/news-releases/general-business-latest-news/environmental-social-governance-list) — `?`, 0 tokens, 0 env hits
15. [https://k2global.co/news-releases/general-business-latest-news/socially-responsible-investing-list](https://k2global.co/news-releases/general-business-latest-news/socially-responsible-investing-list) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `sustainability` × 3
- `environmental` × 2
- `climate` × 2
- `natural` × 1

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
