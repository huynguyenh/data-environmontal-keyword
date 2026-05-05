# Word Count Report: https://www.humla.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,080
- **env_word_count:** 5
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://humla.vc/](https://humla.vc/)

## Sources cited (pages crawled)

1. [https://humla.vc/](https://humla.vc/) — `en`, 1,092 tokens, 1 env hits — keywords: `water`×1
2. [https://humla.vc/about-us](https://humla.vc/about-us) — `en`, 1,121 tokens, 1 env hits — keywords: `water`×1
3. [https://humla.vc/transform](https://humla.vc/transform) — `en`, 367 tokens, 0 env hits
4. [https://humla.vc/family-office](https://humla.vc/family-office) — `en`, 199 tokens, 0 env hits
5. [https://humla.vc/our-team](https://humla.vc/our-team) — `en`, 752 tokens, 1 env hits — keywords: `water`×1
6. [https://humla.vc/portfolio](https://humla.vc/portfolio) — `en`, 1,644 tokens, 0 env hits
7. [https://humla.vc/blog](https://humla.vc/blog) — `en`, 711 tokens, 1 env hits — keywords: `energy`×1
8. [https://humla.vc/blogs/nft-platforms](https://humla.vc/blogs/nft-platforms) — `ca`, 409 tokens, 0 env hits
9. [https://humla.vc/blog?f6f3291f_page=2](https://humla.vc/blog?f6f3291f_page=2) — `en`, 687 tokens, 1 env hits — keywords: `energy`×1
10. [https://humla.vc/blogs/digital-money](https://humla.vc/blogs/digital-money) — `ca`, 409 tokens, 0 env hits
11. [https://humla.vc/blogs/individual-freedom](https://humla.vc/blogs/individual-freedom) — `ca`, 409 tokens, 0 env hits
12. [https://humla.vc/blogs/money-and-time-preference](https://humla.vc/blogs/money-and-time-preference) — `ca`, 411 tokens, 0 env hits
13. [https://humla.vc/blogs/money-demand-and-supply-and-gov-money](https://humla.vc/blogs/money-demand-and-supply-and-gov-money) — `ca`, 414 tokens, 0 env hits
14. [https://humla.vc/blogs/functions-of-money](https://humla.vc/blogs/functions-of-money) — `ca`, 410 tokens, 0 env hits
15. [https://humla.vc/blogs/altcoins](https://humla.vc/blogs/altcoins) — `en`, 45 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 3
- `energy` × 2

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
