# Word Count Report: https://www.prefer.coffee

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,484
- **env_word_count:** 94
- **env_orientation_raw:** 2.70%

## Multi-language alternates declared by site

- `en` → [https://prefer.coffee/](https://prefer.coffee/)

## Sources cited (pages crawled)

1. [https://prefer.coffee/](https://prefer.coffee/) — `en`, 525 tokens, 11 env hits — keywords: `sustainable`×4, `climate`×3, `carbon`×2, `sustainability`×1, `eroding`×1
2. [https://prefer.coffee/sustainability](https://prefer.coffee/sustainability) — `en`, 276 tokens, 10 env hits — keywords: `sustainability`×2, `climate`×1, `water`×1, `polluting`×1, `emissions`×1, `environment`×1, `environmental-impacts-of-food`×1, `sustainable`×1, `carbon`×1
3. [https://prefer.coffee/technology](https://prefer.coffee/technology) — `en`, 467 tokens, 5 env hits — keywords: `carbon`×2, `sustainability`×1, `sustainable`×1, `environmental`×1
4. [https://prefer.coffee/product/iced-oat-latte](https://prefer.coffee/product/iced-oat-latte) — `en`, 374 tokens, 13 env hits — keywords: `sustainable`×8, `water`×3, `sustainability`×1, `energy`×1
5. [https://prefer.coffee/buy-online](https://prefer.coffee/buy-online) — `en`, 145 tokens, 2 env hits — keywords: `sustainability`×1, `sustainable`×1
6. [https://prefer.coffee/preferchoc](https://prefer.coffee/preferchoc) — `en`, 357 tokens, 11 env hits — keywords: `sustainable`×9, `sustainability`×1, `carbon`×1
7. [https://prefer.coffee/buy-irl](https://prefer.coffee/buy-irl) — `en`, 50 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://prefer.coffee/preferroast](https://prefer.coffee/preferroast) — `en`, 400 tokens, 11 env hits — keywords: `sustainable`×9, `sustainability`×1, `carbon`×1
9. [https://prefer.coffee/press](https://prefer.coffee/press) — `en`, 215 tokens, 4 env hits — keywords: `waste`×2, `sustainability`×1, `carbon`×1
10. [https://prefer.coffee/product/iced-black](https://prefer.coffee/product/iced-black) — `en`, 321 tokens, 13 env hits — keywords: `sustainable`×8, `water`×3, `sustainability`×1, `energy`×1
11. [https://prefer.coffee/product/iced-white](https://prefer.coffee/product/iced-white) — `en`, 354 tokens, 13 env hits — keywords: `sustainable`×8, `water`×3, `sustainability`×1, `energy`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 49
- `sustainability` × 12
- `water` × 10
- `carbon` × 8
- `climate` × 4
- `energy` × 3
- `waste` × 2
- `eroding` × 1
- `polluting` × 1
- `emissions` × 1
- `environment` × 1
- `environmental-impacts-of-food` × 1
- `environmental` × 1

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
