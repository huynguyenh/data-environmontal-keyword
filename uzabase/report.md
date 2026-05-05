# Word Count Report: https://uzabaseglobal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,293
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Multi-language alternates declared by site

- `en` → [https://uzabaseglobal.com/](https://uzabaseglobal.com/)

## Sources cited (pages crawled)

1. [https://uzabaseglobal.com/](https://uzabaseglobal.com/) — `en`, 364 tokens, 0 env hits
2. [https://uzabaseglobal.com/about-us](https://uzabaseglobal.com/about-us) — `en`, 555 tokens, 0 env hits
3. [https://uzabaseglobal.com/products/data-feed/newspicks-sentiment](https://uzabaseglobal.com/products/data-feed/newspicks-sentiment) — `en`, 366 tokens, 0 env hits
4. [https://uzabaseglobal.com/products/data-feed/japan-corporate-governance](https://uzabaseglobal.com/products/data-feed/japan-corporate-governance) — `en`, 293 tokens, 0 env hits
5. [https://uzabaseglobal.com/products/data-feed/research-reports](https://uzabaseglobal.com/products/data-feed/research-reports) — `en`, 533 tokens, 0 env hits
6. [https://uzabaseglobal.com/products/data-feed/global-startup-data-feed](https://uzabaseglobal.com/products/data-feed/global-startup-data-feed) — `en`, 464 tokens, 0 env hits
7. [https://uzabaseglobal.com/industries/financial/hedge-funds](https://uzabaseglobal.com/industries/financial/hedge-funds) — `en`, 208 tokens, 0 env hits
8. [https://uzabaseglobal.com/industries/financial/banks](https://uzabaseglobal.com/industries/financial/banks) — `en`, 308 tokens, 0 env hits
9. [https://uzabaseglobal.com/products/expert-networks/expert-networks](https://uzabaseglobal.com/products/expert-networks/expert-networks) — `en`, 798 tokens, 1 env hits — keywords: `energy`×1
10. [https://uzabaseglobal.com/products/data-feed/asia-private-data-feed](https://uzabaseglobal.com/products/data-feed/asia-private-data-feed) — `en`, 501 tokens, 0 env hits
11. [https://uzabaseglobal.com/industries/ai-companies](https://uzabaseglobal.com/industries/ai-companies) — `en`, 199 tokens, 0 env hits
12. [https://uzabaseglobal.com/products/products](https://uzabaseglobal.com/products/products) — `en`, 584 tokens, 0 env hits
13. [https://uzabaseglobal.com/industries/consulting](https://uzabaseglobal.com/industries/consulting) — `en`, 296 tokens, 0 env hits
14. [https://uzabaseglobal.com/industries/financial/asset-management](https://uzabaseglobal.com/industries/financial/asset-management) — `en`, 328 tokens, 0 env hits
15. [https://uzabaseglobal.com/products/data-feed/speeda-user-ranking-data](https://uzabaseglobal.com/products/data-feed/speeda-user-ranking-data) — `en`, 496 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
