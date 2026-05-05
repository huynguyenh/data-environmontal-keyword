# Word Count Report: https://www.nektar.ai

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 26,550
- **env_word_count:** 22
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://nektar.ai/](https://nektar.ai/)

## Sources cited (pages crawled)

1. [https://nektar.ai/](https://nektar.ai/) — `en`, 993 tokens, 1 env hits — keywords: `natural`×1
2. [https://nektar.ai/top-5-trends-that-will-impact-sales-operations-in-2025](https://nektar.ai/top-5-trends-that-will-impact-sales-operations-in-2025) — `en`, 1,514 tokens, 1 env hits — keywords: `environment`×1
3. [https://nektar.ai/top-5-trends-that-will-impact-sales-operations-in-2025-2](https://nektar.ai/top-5-trends-that-will-impact-sales-operations-in-2025-2) — `en`, 2,839 tokens, 2 env hits — keywords: `waters`×1, `environments`×1
4. [https://nektar.ai/everything-you-need-to-know-about-sales-commission-structures](https://nektar.ai/everything-you-need-to-know-about-sales-commission-structures) — `en`, 2,784 tokens, 0 env hits
5. [https://nektar.ai/everything-you-need-to-know-about-gross-revenue-retention](https://nektar.ai/everything-you-need-to-know-about-gross-revenue-retention) — `en`, 1,703 tokens, 1 env hits — keywords: `eroded`×1
6. [https://nektar.ai/everything-you-need-to-know-about-revenue-forecasting](https://nektar.ai/everything-you-need-to-know-about-revenue-forecasting) — `en`, 2,783 tokens, 0 env hits
7. [https://nektar.ai/5-crm-data-challenges-that-impact-sales-productivity](https://nektar.ai/5-crm-data-challenges-that-impact-sales-productivity) — `en`, 2,299 tokens, 6 env hits — keywords: `environment`×3, `wasted`×2, `sustainable`×1
8. [https://nektar.ai/everything-you-need-to-know-about-sales-territory-mapping](https://nektar.ai/everything-you-need-to-know-about-sales-territory-mapping) — `en`, 2,890 tokens, 1 env hits — keywords: `waste`×1
9. [https://nektar.ai/9-sales-commission-software-for-2025](https://nektar.ai/9-sales-commission-software-for-2025) — `en`, 2,532 tokens, 6 env hits — keywords: `sustainability`×3, `eco-friendly`×1, `carbon`×1, `watershed`×1
10. [https://nektar.ai/book-a-demo?utm_source=sales-commission-software-blog&utm_medium=sales-commission-software-blog-cta&utm_campaign=sales-commission-software-blog](https://nektar.ai/book-a-demo?utm_source=sales-commission-software-blog&utm_medium=sales-commission-software-blog-cta&utm_campaign=sales-commission-software-blog) — `en`, 146 tokens, 0 env hits
11. [https://nektar.ai/ai-product-page](https://nektar.ai/ai-product-page) — `en`, 1,803 tokens, 0 env hits
12. [https://nektar.ai/sales](https://nektar.ai/sales) — `en`, 186 tokens, 0 env hits
13. [https://nektar.ai/marops](https://nektar.ai/marops) — `en`, 251 tokens, 0 env hits
14. [https://nektar.ai/revops](https://nektar.ai/revops) — `en`, 287 tokens, 0 env hits
15. [https://nektar.ai/data-processing-agreement](https://nektar.ai/data-processing-agreement) — `en`, 3,540 tokens, 4 env hits — keywords: `natural`×4

## Env-word breakdown (matched, in original language)

- `natural` × 5
- `environment` × 4
- `sustainability` × 3
- `wasted` × 2
- `waters` × 1
- `environments` × 1
- `eroded` × 1
- `sustainable` × 1
- `waste` × 1
- `eco-friendly` × 1
- `carbon` × 1
- `watershed` × 1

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
