# Word Count Report: https://www.snuugo.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,331
- **env_word_count:** 33
- **env_orientation_raw:** 0.45%

## Multi-language alternates declared by site

- `en` → [https://snuugo.com/](https://snuugo.com/)

## Sources cited (pages crawled)

1. [https://snuugo.com/](https://snuugo.com/) — `en`, 784 tokens, 2 env hits — keywords: `rechargeable`×2
2. [https://snuugo.com/pages/about](https://snuugo.com/pages/about) — `en`, 468 tokens, 0 env hits
3. [https://snuugo.com/products/snuugo-wearable-breast-pump](https://snuugo.com/products/snuugo-wearable-breast-pump) — `en`, 2,158 tokens, 7 env hits — keywords: `rechargeable`×4, `natural`×2, `wastage`×1
4. [https://snuugo.com/products/snuugo-duocare-uv-steriliser-water-dispenser](https://snuugo.com/products/snuugo-duocare-uv-steriliser-water-dispenser) — `en`, 1,774 tokens, 17 env hits — keywords: `water`×11, `rechargeable`×3, `natural`×2, `wastage`×1
5. [https://snuugo.com/products/snuugo-steam-multi-function-steam-steriliser](https://snuugo.com/products/snuugo-steam-multi-function-steam-steriliser) — `en`, 1,643 tokens, 6 env hits — keywords: `rechargeable`×3, `natural`×2, `wastage`×1
6. [https://snuugo.com/t4s_pr_url](https://snuugo.com/t4s_pr_url) — `?`, 0 tokens, 0 env hits
7. [https://snuugo.com/pages/accessories-page](https://snuugo.com/pages/accessories-page) — `en`, 324 tokens, 1 env hits — keywords: `natural`×1
8. [https://snuugo.com/search](https://snuugo.com/search) — `en`, 61 tokens, 0 env hits
9. [https://snuugo.com/pages/find-your-fit](https://snuugo.com/pages/find-your-fit) — `en`, 62 tokens, 0 env hits
10. [https://snuugo.com/account](https://snuugo.com/account) — `?`, 0 tokens, 0 env hits
11. [https://snuugo.com/sitemap_products_1.xml?from=7759802466543&amp;to=8927260639471](https://snuugo.com/sitemap_products_1.xml?from=7759802466543&amp;to=8927260639471) — `?`, 0 tokens, 0 env hits
12. [https://snuugo.com/products/t4s_pr_url](https://snuugo.com/products/t4s_pr_url) — `?`, 0 tokens, 0 env hits
13. [https://snuugo.com/sitemap_pages_1.xml?from=99134144751&amp;to=102544867567](https://snuugo.com/sitemap_pages_1.xml?from=99134144751&amp;to=102544867567) — `?`, 0 tokens, 0 env hits
14. [https://snuugo.com/sitemap_collections_1.xml?from=398725218543&amp;to=405730164975](https://snuugo.com/sitemap_collections_1.xml?from=398725218543&amp;to=405730164975) — `?`, 0 tokens, 0 env hits
15. [https://snuugo.com/blogs/news](https://snuugo.com/blogs/news) — `en`, 57 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `rechargeable` × 12
- `water` × 11
- `natural` × 7
- `wastage` × 3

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
