# Word Count Report: https://www.teamflash.gg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 2,942
- **env_word_count:** 6
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `vi` → [https://teamflash.gg/](https://teamflash.gg/)

## Sources cited (pages crawled)

1. [https://teamflash.gg/](https://teamflash.gg/) — `vi`, 354 tokens, 1 env hits — keywords: `năng lượng`×1
2. [https://teamflash.gg/blogs/about-us/team-flash](https://teamflash.gg/blogs/about-us/team-flash) — `en`, 283 tokens, 0 env hits
3. [https://teamflash.gg/pages/about-us](https://teamflash.gg/pages/about-us) — `vi`, 137 tokens, 0 env hits
4. [https://teamflash.gg/pages/about-team-flash](https://teamflash.gg/pages/about-team-flash) — `en`, 45 tokens, 0 env hits
5. [https://teamflash.gg/blogs/about-us](https://teamflash.gg/blogs/about-us) — `vi`, 107 tokens, 1 env hits — keywords: `năng lượng`×1
6. [https://teamflash.gg/blogs/about-us/www.teamflash.gg](https://teamflash.gg/blogs/about-us/www.teamflash.gg) — `?`, 0 tokens, 0 env hits
7. [https://teamflash.gg/products/ao-thun-loai-1-den](https://teamflash.gg/products/ao-thun-loai-1-den) — `?`, 0 tokens, 0 env hits
8. [https://teamflash.gg/products/nhan-ban-tu-nhan-ban-tu-ao-thun-team-flash-2025-mau-den](https://teamflash.gg/products/nhan-ban-tu-nhan-ban-tu-ao-thun-team-flash-2025-mau-den) — `vi`, 1,127 tokens, 2 env hits — keywords: `độc hại`×2
9. [https://teamflash.gg/blogs/news](https://teamflash.gg/blogs/news) — `vi`, 348 tokens, 2 env hits — keywords: `năng lượng`×2
10. [https://teamflash.gg/blogs/honor-of-kings-philippines](https://teamflash.gg/blogs/honor-of-kings-philippines) — `en`, 43 tokens, 0 env hits
11. [https://teamflash.gg/blogs/free-fires](https://teamflash.gg/blogs/free-fires) — `en`, 55 tokens, 0 env hits
12. [https://teamflash.gg/pages/dieu-khoan-dich-vu](https://teamflash.gg/pages/dieu-khoan-dich-vu) — `vi`, 236 tokens, 0 env hits
13. [https://teamflash.gg/blogs/burn-x-flash](https://teamflash.gg/blogs/burn-x-flash) — `en`, 74 tokens, 0 env hits
14. [https://teamflash.gg/collections/casual-wear](https://teamflash.gg/collections/casual-wear) — `vi`, 66 tokens, 0 env hits
15. [https://teamflash.gg/blogs/aov-en](https://teamflash.gg/blogs/aov-en) — `en`, 67 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `năng lượng` × 4
- `độc hại` × 2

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
