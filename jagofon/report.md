# Word Count Report: https://jagofon.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** id
- **languages_available:** id, en (primary: `id`)
- **translated:** 0
- **total_word_count:** 6,999
- **env_word_count:** 7
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `id` → [https://jagofon.com](https://jagofon.com)
- `en` → [https://jagofon.com/en/](https://jagofon.com/en/)

## Sources cited (pages crawled)

1. [https://jagofon.com/](https://jagofon.com/) — `id`, 997 tokens, 0 env hits
2. [https://jagofon.com/about-us](https://jagofon.com/about-us) — `id`, 609 tokens, 0 env hits
3. [https://jagofon.com/en/about-us](https://jagofon.com/en/about-us) — `mixed`, 583 tokens, 0 env hits
4. [https://jagofon.com/product/apple-iphone-xr-64-gb-white-20808](https://jagofon.com/product/apple-iphone-xr-64-gb-white-20808) — `id`, 929 tokens, 2 env hits — keywords: `water`×1, `natural`×1
5. [https://jagofon.com/product/apple-iphone-15-plus-128-gb-blue-20497](https://jagofon.com/product/apple-iphone-15-plus-128-gb-blue-20497) — `id`, 286 tokens, 0 env hits
6. [https://jagofon.com/product/apple-iphone-11-64-gb-red-19912](https://jagofon.com/product/apple-iphone-11-64-gb-red-19912) — `id`, 977 tokens, 2 env hits — keywords: `water`×1, `natural`×1
7. [https://jagofon.com/product/oppo-reno6-128-gb-8-gb-stellar-black-11151](https://jagofon.com/product/oppo-reno6-128-gb-8-gb-stellar-black-11151) — `id`, 253 tokens, 0 env hits
8. [https://jagofon.com/product/apple-iphone-12-pro-128-gb-graphite-20476](https://jagofon.com/product/apple-iphone-12-pro-128-gb-graphite-20476) — `id`, 365 tokens, 2 env hits — keywords: `water`×1, `natural`×1
9. [https://jagofon.com/account](https://jagofon.com/account) — `?`, 0 tokens, 0 env hits
10. [https://jagofon.com/resale/trade-in](https://jagofon.com/resale/trade-in) — `id`, 17 tokens, 0 env hits
11. [https://jagofon.com/resale/buyback](https://jagofon.com/resale/buyback) — `id`, 11 tokens, 0 env hits
12. [https://jagofon.com/flash-sale](https://jagofon.com/flash-sale) — `id`, 15 tokens, 0 env hits
13. [https://jagofon.com/model/galaxy-s10](https://jagofon.com/model/galaxy-s10) — `id`, 1,617 tokens, 1 env hits — keywords: `air`×1
14. [https://jagofon.com/product/apple-airpods-max-h1-headphone-space-grey-20633](https://jagofon.com/product/apple-airpods-max-h1-headphone-space-grey-20633) — `id`, 156 tokens, 0 env hits
15. [https://jagofon.com/product/apple-apple-watch-se-2-40-mm-midnight-white-sport-band-20675](https://jagofon.com/product/apple-apple-watch-se-2-40-mm-midnight-white-sport-band-20675) — `id`, 184 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 3
- `natural` × 3
- `air` × 1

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
