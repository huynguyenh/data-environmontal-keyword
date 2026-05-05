# Word Count Report: https://www.goodiewholesale.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,924
- **env_word_count:** 78
- **env_orientation_raw:** 0.49%

## Multi-language alternates declared by site

- `en` → [https://goodiewholesale.com/](https://goodiewholesale.com/)

## Sources cited (pages crawled)

1. [https://goodiewholesale.com/](https://goodiewholesale.com/) — `en`, 800 tokens, 1 env hits — keywords: `eco-friendly`×1
2. [https://goodiewholesale.com/product-main/product-Sustainable](https://goodiewholesale.com/product-main/product-Sustainable) — `en`, 3,303 tokens, 18 env hits — keywords: `natural`×16, `sustainable`×2
3. [https://goodiewholesale.com/product-main/product-Sustainable-2](https://goodiewholesale.com/product-main/product-Sustainable-2) — `en`, 3,183 tokens, 18 env hits — keywords: `natural`×16, `sustainable`×2
4. [https://goodiewholesale.com/blog-content/about-goodie-wholesale](https://goodiewholesale.com/blog-content/about-goodie-wholesale) — `mixed`, 51 tokens, 0 env hits
5. [https://goodiewholesale.com/product-main](https://goodiewholesale.com/product-main) — `en`, 683 tokens, 5 env hits — keywords: `natural`×4, `sustainable`×1
6. [https://goodiewholesale.com/newsroom](https://goodiewholesale.com/newsroom) — `en`, 477 tokens, 0 env hits
7. [https://goodiewholesale.com/product-main/product-Gloves](https://goodiewholesale.com/product-main/product-Gloves) — `en`, 342 tokens, 1 env hits — keywords: `sustainable`×1
8. [https://goodiewholesale.com/product-main/product-Gloves-2](https://goodiewholesale.com/product-main/product-Gloves-2) — `en`, 1,179 tokens, 1 env hits — keywords: `sustainable`×1
9. [https://goodiewholesale.com/product-main/product-Thermal-Rolls](https://goodiewholesale.com/product-main/product-Thermal-Rolls) — `en`, 135 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://goodiewholesale.com/product-main/product-Plastic](https://goodiewholesale.com/product-main/product-Plastic) — `en`, 1,209 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://goodiewholesale.com/product-main/product-Plastic-2](https://goodiewholesale.com/product-main/product-Plastic-2) — `en`, 1,155 tokens, 1 env hits — keywords: `sustainable`×1
12. [https://goodiewholesale.com/product-main/product-Condiments](https://goodiewholesale.com/product-main/product-Condiments) — `en`, 741 tokens, 9 env hits — keywords: `preserved`×9
13. [https://goodiewholesale.com/product-main/product-Condiments-2](https://goodiewholesale.com/product-main/product-Condiments-2) — `en`, 690 tokens, 12 env hits — keywords: `preserved`×12
14. [https://goodiewholesale.com/product-main/product-Cleaning](https://goodiewholesale.com/product-main/product-Cleaning) — `en`, 1,021 tokens, 5 env hits — keywords: `air`×4, `sustainable`×1
15. [https://goodiewholesale.com/product-main/product-Cleaning-2](https://goodiewholesale.com/product-main/product-Cleaning-2) — `en`, 955 tokens, 5 env hits — keywords: `air`×4, `sustainable`×1

## Env-word breakdown (matched, in original language)

- `natural` × 36
- `preserved` × 21
- `sustainable` × 12
- `air` × 8
- `eco-friendly` × 1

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
