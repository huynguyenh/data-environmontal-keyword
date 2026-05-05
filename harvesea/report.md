# Word Count Report: https://www.harvesea.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,614
- **env_word_count:** 2
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://harvesea.com/](https://harvesea.com/)

## Sources cited (pages crawled)

1. [https://harvesea.com/](https://harvesea.com/) — `id`, 413 tokens, 0 env hits
2. [https://harvesea.com/about-us](https://harvesea.com/about-us) — `id`, 257 tokens, 1 env hits — keywords: `waste`×1
3. [https://harvesea.com/products](https://harvesea.com/products) — `id`, 711 tokens, 0 env hits
4. [https://harvesea.com/supplier-platform](https://harvesea.com/supplier-platform) — `id`, 208 tokens, 0 env hits
5. [https://harvesea.com/produk-mbg](https://harvesea.com/produk-mbg) — `id`, 319 tokens, 1 env hits — keywords: `natural`×1
6. [https://harvesea.com/product/dori-fillet-1kg-copy](https://harvesea.com/product/dori-fillet-1kg-copy) — `id`, 178 tokens, 0 env hits
7. [https://harvesea.com/product/windu-utuh-1kg](https://harvesea.com/product/windu-utuh-1kg) — `id`, 171 tokens, 0 env hits
8. [https://harvesea.com/product/vaname-utuh](https://harvesea.com/product/vaname-utuh) — `id`, 174 tokens, 0 env hits
9. [https://harvesea.com/product/cumi-tube-iqf-1kg](https://harvesea.com/product/cumi-tube-iqf-1kg) — `id`, 182 tokens, 0 env hits
10. [https://harvesea.com/product/tuna-steak-500gr](https://harvesea.com/product/tuna-steak-500gr) — `id`, 183 tokens, 0 env hits
11. [https://harvesea.com/product/salmon-sushi-grade](https://harvesea.com/product/salmon-sushi-grade) — `id`, 209 tokens, 0 env hits
12. [https://harvesea.com/product/salmon-fillet-2kg-sushi-grade](https://harvesea.com/product/salmon-fillet-2kg-sushi-grade) — `id`, 221 tokens, 0 env hits
13. [https://harvesea.com/product/cumi-bangka-utuh](https://harvesea.com/product/cumi-bangka-utuh) — `id`, 188 tokens, 0 env hits
14. [https://harvesea.com/product/kakap-merah-fillet](https://harvesea.com/product/kakap-merah-fillet) — `id`, 144 tokens, 0 env hits
15. [https://harvesea.com/product-category/cumi](https://harvesea.com/product-category/cumi) — `en`, 56 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 1
- `natural` × 1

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
