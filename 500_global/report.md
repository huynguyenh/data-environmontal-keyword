# Word Count Report: https://www.500.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 14,740
- **env_word_count:** 213
- **env_orientation_raw:** 1.45%

## Sources cited (pages crawled)

1. [https://500.co/](https://500.co/) — `en`, 1,320 tokens, 4 env hits — keywords: `sustainable`×4
2. [https://500.co/strategy/sustainable-growth](https://500.co/strategy/sustainable-growth) — `en`, 1,964 tokens, 35 env hits — keywords: `sustainable`×25, `climate`×9, `environmental`×1
3. [https://500.co/content/alaa-murabit-sustainable-growth-strategy](https://500.co/content/alaa-murabit-sustainable-growth-strategy) — `en`, 789 tokens, 19 env hits — keywords: `sustainable`×13, `climate`×4, `sustainability`×1, `environment`×1
4. [https://500.co//strategy/sustainable-growth](https://500.co//strategy/sustainable-growth) — `en`, 1,964 tokens, 35 env hits — keywords: `sustainable`×25, `climate`×9, `environmental`×1
5. [https://500.co/newsletter-sign-up](https://500.co/newsletter-sign-up) — `en`, 83 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://500.co/directory](https://500.co/directory) — `en`, 272 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://500.co/venture-education/vcu/stanford](https://500.co/venture-education/vcu/stanford) — `en`, 1,213 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://500.co/funds](https://500.co/funds) — `en`, 1,118 tokens, 5 env hits — keywords: `sustainable`×4, `climate`×1
9. [https://500.co/content](https://500.co/content) — `en`, 238 tokens, 5 env hits — keywords: `sustainable`×4, `energy`×1
10. [https://500.co/focus/sustainable-innovation](https://500.co/focus/sustainable-innovation) — `en`, 1,209 tokens, 32 env hits — keywords: `sustainable`×19, `sustainability`×6, `environmental`×2, `energy`×2, `climate`×2, `environment`×1
11. [https://500.co/content/africa-building-scalable-sustainable-startups](https://500.co/content/africa-building-scalable-sustainable-startups) — `en`, 1,063 tokens, 10 env hits — keywords: `sustainable`×6, `energy`×2, `sustainability`×1, `environments`×1
12. [https://500.co/content/trends-and-technologies-shaping-the-sustainability-wave](https://500.co/content/trends-and-technologies-shaping-the-sustainability-wave) — `en`, 1,441 tokens, 33 env hits — keywords: `sustainable`×8, `climate`×8, `sustainability`×5, `carbon`×4, `energy`×3, `emissions`×3, `natural`×1, `environment`×1
13. [https://500.co/content/500-global-seeks-startups-with-sustainable-technology-focus](https://500.co/content/500-global-seeks-startups-with-sustainable-technology-focus) — `en`, 467 tokens, 7 env hits — keywords: `sustainable`×5, `energy`×1, `climate`×1
14. [https://500.co/content/eco-cart-simplifies-sustainable-shopping-for-eco-conscious-buyers](https://500.co/content/eco-cart-simplifies-sustainable-shopping-for-eco-conscious-buyers) — `en`, 1,333 tokens, 17 env hits — keywords: `sustainable`×6, `climate`×4, `carbon`×3, `environment`×2, `environmentally-minded`×1, `sustainability`×1
15. [https://500.co/content?categories=Sustainable+Innovation](https://500.co/content?categories=Sustainable+Innovation) — `en`, 266 tokens, 8 env hits — keywords: `sustainable`×7, `climate`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 129
- `climate` × 39
- `sustainability` × 14
- `energy` × 9
- `carbon` × 7
- `environment` × 5
- `environmental` × 4
- `emissions` × 3
- `environments` × 1
- `natural` × 1
- `environmentally-minded` × 1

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
