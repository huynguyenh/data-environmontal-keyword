# Word Count Report: https://www.oatside.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,272
- **env_word_count:** 159
- **env_orientation_raw:** 1.04%

## Multi-language alternates declared by site

- `en` → [https://oatside.com/](https://oatside.com/)

## Sources cited (pages crawled)

1. [https://oatside.com/](https://oatside.com/) — `en`, 981 tokens, 12 env hits — keywords: `water`×12
2. [https://oatside.com/products/chocolate](https://oatside.com/products/chocolate) — `en`, 1,179 tokens, 15 env hits — keywords: `water`×13, `sustainable`×1, `emissions`×1
3. [https://oatside.com/products/chocolate-malt](https://oatside.com/products/chocolate-malt) — `en`, 1,118 tokens, 12 env hits — keywords: `water`×12
4. [https://oatside.com/products/protein-vanilla-flavoured](https://oatside.com/products/protein-vanilla-flavoured) — `en`, 1,144 tokens, 13 env hits — keywords: `water`×12, `energy`×1
5. [https://oatside.com/products/matcha](https://oatside.com/products/matcha) — `en`, 1,120 tokens, 13 env hits — keywords: `water`×12, `energy`×1
6. [https://oatside.com/products/caramel-macchiato](https://oatside.com/products/caramel-macchiato) — `en`, 1,071 tokens, 12 env hits — keywords: `water`×12
7. [https://oatside.com/products/oat-latte](https://oatside.com/products/oat-latte) — `en`, 1,116 tokens, 12 env hits — keywords: `water`×12
8. [https://oatside.com/products/protein-chocolate](https://oatside.com/products/protein-chocolate) — `en`, 1,139 tokens, 13 env hits — keywords: `water`×12, `energy`×1
9. [https://oatside.com/products/barista-blend](https://oatside.com/products/barista-blend) — `en`, 1,257 tokens, 16 env hits — keywords: `water`×13, `watery`×1, `sustainable`×1, `emissions`×1
10. [https://oatside.com/recipes](https://oatside.com/recipes) — `en`, 957 tokens, 12 env hits — keywords: `water`×12
11. [https://oatside.com/frequently-asked-questions](https://oatside.com/frequently-asked-questions) — `en`, 2,565 tokens, 14 env hits — keywords: `sustainable`×3, `emissions`×2, `water`×2, `preservatives`×2, `watermelon`×1, `carbon`×1, `environmental`×1, `sustainability`×1, `preservation`×1
12. [https://oatside.com/ourstory](https://oatside.com/ourstory) — `en`, 383 tokens, 2 env hits — keywords: `wateriness`×2
13. [https://oatside.com/dear-cows](https://oatside.com/dear-cows) — `en`, 174 tokens, 1 env hits — keywords: `toxic`×1
14. [https://oatside.com/the-oatside-of-life](https://oatside.com/the-oatside-of-life) — `en`, 87 tokens, 0 env hits
15. [https://oatside.com/products](https://oatside.com/products) — `en`, 981 tokens, 12 env hits — keywords: `water`×12

## Env-word breakdown (matched, in original language)

- `water` × 136
- `sustainable` × 5
- `emissions` × 4
- `energy` × 3
- `preservatives` × 2
- `wateriness` × 2
- `watery` × 1
- `watermelon` × 1
- `carbon` × 1
- `environmental` × 1
- `sustainability` × 1
- `preservation` × 1
- `toxic` × 1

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
