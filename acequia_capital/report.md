# Word Count Report: https://www.acecap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,483
- **env_word_count:** 24
- **env_orientation_raw:** 0.44%

## Multi-language alternates declared by site

- `en` → [https://acecap.com/](https://acecap.com/)

## Sources cited (pages crawled)

1. [https://acecap.com/](https://acecap.com/) — `en`, 54 tokens, 0 env hits
2. [https://acecap.com/about](https://acecap.com/about) — `en`, 199 tokens, 0 env hits
3. [https://acecap.com/about-1](https://acecap.com/about-1) — `en`, 273 tokens, 2 env hits — keywords: `energy`×2
4. [https://acecap.com/perspectives](https://acecap.com/perspectives) — `en`, 173 tokens, 1 env hits — keywords: `climate`×1
5. [https://acecap.com/portfolio](https://acecap.com/portfolio) — `en`, 123 tokens, 1 env hits — keywords: `energy`×1
6. [https://acecap.com/perspectives/entry-05-xd72r](https://acecap.com/perspectives/entry-05-xd72r) — `en`, 3,163 tokens, 11 env hits — keywords: `energy`×4, `climate`×2, `eroded`×1, `air`×1, `water`×1, `sustainability`×1, `carbon`×1
7. [https://acecap.com/perspectives/entry-05-xd72r-bd7bh](https://acecap.com/perspectives/entry-05-xd72r-bd7bh) — `en`, 863 tokens, 8 env hits — keywords: `energy`×3, `climate`×2, `sustainability`×2, `environment`×1
8. [https://acecap.com/home-1-1](https://acecap.com/home-1-1) — `en`, 54 tokens, 0 env hits
9. [https://acecap.com/home-1-2](https://acecap.com/home-1-2) — `en`, 54 tokens, 0 env hits
10. [https://acecap.com/perspectives?author=649e31de90f5fb2ba0cd5c7a](https://acecap.com/perspectives?author=649e31de90f5fb2ba0cd5c7a) — `en`, 173 tokens, 1 env hits — keywords: `climate`×1
11. [https://acecap.com/perspectives/category/Network](https://acecap.com/perspectives/category/Network) — `en`, 35 tokens, 0 env hits
12. [https://acecap.com/perspectives/category/Team](https://acecap.com/perspectives/category/Team) — `en`, 106 tokens, 0 env hits
13. [https://acecap.com/perspectives/category/Editorial](https://acecap.com/perspectives/category/Editorial) — `en`, 106 tokens, 0 env hits
14. [https://acecap.com/perspectives/category/Investment+Portfolio](https://acecap.com/perspectives/category/Investment+Portfolio) — `en`, 107 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `climate` × 6
- `sustainability` × 3
- `eroded` × 1
- `air` × 1
- `water` × 1
- `carbon` × 1
- `environment` × 1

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
