# Word Count Report: https://niber.tech

## Summary

- **crawl_status:** success
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,486
- **env_word_count:** 36
- **env_orientation_raw:** 1.03%

## Multi-language alternates declared by site

- `en` → [https://niber.tech/](https://niber.tech/)

## Sources cited (pages crawled)

1. [https://niber.tech/](https://niber.tech/) — `en`, 378 tokens, 4 env hits — keywords: `waterproof`×2, `sustainable`×1, `climate`×1
2. [https://niber.tech/niber-technologies-collaborates-with-basf-on-sustainable-membrane-innovation](https://niber.tech/niber-technologies-collaborates-with-basf-on-sustainable-membrane-innovation) — `en`, 261 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `environmentally`×1
3. [https://niber.tech/about-us](https://niber.tech/about-us) — `en`, 356 tokens, 4 env hits — keywords: `sustainable`×3, `sustainability`×1
4. [https://niber.tech/technology](https://niber.tech/technology) — `en`, 237 tokens, 2 env hits — keywords: `waterproof`×1, `environmental`×1
5. [https://niber.tech/professional](https://niber.tech/professional) — `en`, 243 tokens, 1 env hits — keywords: `water`×1
6. [https://niber.tech/electrospinning-the-science-behind-ultra-breathable](https://niber.tech/electrospinning-the-science-behind-ultra-breathable) — `en`, 439 tokens, 4 env hits — keywords: `waterproof`×2, `sustainability`×1, `water`×1
7. [https://niber.tech/pfas-free-performance-materials-what-comes-next-for-waterproof-breathable-textiles](https://niber.tech/pfas-free-performance-materials-what-comes-next-for-waterproof-breathable-textiles) — `en`, 378 tokens, 4 env hits — keywords: `waterproof`×3, `water`×1
8. [https://niber.tech/richard-beck-appointed-as-president-of-niber-technologies](https://niber.tech/richard-beck-appointed-as-president-of-niber-technologies) — `en`, 377 tokens, 1 env hits — keywords: `waterproof`×1
9. [https://niber.tech/consumer](https://niber.tech/consumer) — `en`, 243 tokens, 4 env hits — keywords: `water`×1, `sustainable`×1, `sustainability`×1, `recyclable`×1
10. [https://niber.tech/media](https://niber.tech/media) — `en`, 273 tokens, 4 env hits — keywords: `waterproof`×2, `sustainable`×1, `climate`×1
11. [https://niber.tech/category/featured](https://niber.tech/category/featured) — `en`, 62 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://niber.tech/category/news-and-media](https://niber.tech/category/news-and-media) — `en`, 239 tokens, 4 env hits — keywords: `waterproof`×3, `climate`×1

## Env-word breakdown (matched, in original language)

- `waterproof` × 14
- `sustainable` × 8
- `sustainability` × 4
- `water` × 4
- `climate` × 3
- `environmentally` × 1
- `environmental` × 1
- `recyclable` × 1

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
