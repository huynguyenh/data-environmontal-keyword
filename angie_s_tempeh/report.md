# Word Count Report: https://www.angiestempeh.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,455
- **env_word_count:** 51
- **env_orientation_raw:** 0.68%

## Multi-language alternates declared by site

- `en` → [https://angiestempeh.com/](https://angiestempeh.com/)

## Sources cited (pages crawled)

1. [https://angiestempeh.com/](https://angiestempeh.com/) — `en`, 387 tokens, 0 env hits
2. [https://angiestempeh.com/pages/about](https://angiestempeh.com/pages/about) — `en`, 351 tokens, 2 env hits — keywords: `natural`×1, `sustainable`×1
3. [https://angiestempeh.com/products/organic-soybean-tempeh](https://angiestempeh.com/products/organic-soybean-tempeh) — `en`, 559 tokens, 5 env hits — keywords: `water`×5
4. [https://angiestempeh.com/products/one-of-each-bundle-pack-6-flavours-savings-3](https://angiestempeh.com/products/one-of-each-bundle-pack-6-flavours-savings-3) — `en`, 538 tokens, 4 env hits — keywords: `water`×4
5. [https://angiestempeh.com/products/handcrafted-organic-tempeh-chips](https://angiestempeh.com/products/handcrafted-organic-tempeh-chips) — `en`, 601 tokens, 4 env hits — keywords: `water`×4
6. [https://angiestempeh.com/pages/product-faq](https://angiestempeh.com/pages/product-faq) — `en`, 647 tokens, 2 env hits — keywords: `preserve`×1, `environment`×1
7. [https://angiestempeh.com/products/limited-edition-black-green-bean](https://angiestempeh.com/products/limited-edition-black-green-bean) — `en`, 529 tokens, 5 env hits — keywords: `water`×5
8. [https://angiestempeh.com/products/organic-chickpea-tempeh](https://angiestempeh.com/products/organic-chickpea-tempeh) — `en`, 545 tokens, 6 env hits — keywords: `water`×5, `natural`×1
9. [https://angiestempeh.com/products/organic-quinoa-tempeh](https://angiestempeh.com/products/organic-quinoa-tempeh) — `en`, 534 tokens, 6 env hits — keywords: `water`×5, `natural`×1
10. [https://angiestempeh.com/products/organic-buckwheat-tempeh](https://angiestempeh.com/products/organic-buckwheat-tempeh) — `en`, 553 tokens, 5 env hits — keywords: `water`×5
11. [https://angiestempeh.com/products/organic-soybean-adzuki-bean-blended-tempeh](https://angiestempeh.com/products/organic-soybean-adzuki-bean-blended-tempeh) — `en`, 504 tokens, 5 env hits — keywords: `water`×5
12. [https://angiestempeh.com/pages/media](https://angiestempeh.com/pages/media) — `en`, 156 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://angiestempeh.com/pages/tempeh-bak-kwa](https://angiestempeh.com/pages/tempeh-bak-kwa) — `en`, 797 tokens, 1 env hits — keywords: `air`×1
14. [https://angiestempeh.com/pages/order-delivery-faq](https://angiestempeh.com/pages/order-delivery-faq) — `en`, 263 tokens, 1 env hits — keywords: `preserve`×1
15. [https://angiestempeh.com/blogs/recipes](https://angiestempeh.com/blogs/recipes) — `en`, 491 tokens, 4 env hits — keywords: `water`×4

## Env-word breakdown (matched, in original language)

- `water` × 42
- `natural` × 3
- `sustainable` × 2
- `preserve` × 2
- `environment` × 1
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
