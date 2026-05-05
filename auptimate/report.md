# Word Count Report: https://www.auptimate.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,171
- **env_word_count:** 12
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://auptimate.com/](https://auptimate.com/)

## Sources cited (pages crawled)

1. [https://auptimate.com/](https://auptimate.com/) — `en`, 589 tokens, 0 env hits
2. [https://auptimate.com/about](https://auptimate.com/about) — `en`, 610 tokens, 0 env hits
3. [https://auptimate.com/about/our-partners](https://auptimate.com/about/our-partners) — `en`, 132 tokens, 0 env hits
4. [https://auptimate.com/resources/particle-alliance-investing-in-high-impact-startups-for-a-sustainable-future](https://auptimate.com/resources/particle-alliance-investing-in-high-impact-startups-for-a-sustainable-future) — `en`, 558 tokens, 8 env hits — keywords: `sustainable`×3, `sustainability`×2, `climate`×2, `environmental`×1
5. [https://auptimate.com/resources/10-surprising-truths-about-angel-investors](https://auptimate.com/resources/10-surprising-truths-about-angel-investors) — `en`, 736 tokens, 3 env hits — keywords: `sustainable`×1, `energy`×1, `environmental`×1
6. [https://auptimate.com/solutions](https://auptimate.com/solutions) — `en`, 1,208 tokens, 0 env hits
7. [https://auptimate.com/products/syndicate-spv](https://auptimate.com/products/syndicate-spv) — `en`, 754 tokens, 0 env hits
8. [https://auptimate.com/products/multi-asset-syndicate](https://auptimate.com/products/multi-asset-syndicate) — `en`, 771 tokens, 0 env hits
9. [https://auptimate.com/products-fund-administration](https://auptimate.com/products-fund-administration) — `en`, 755 tokens, 0 env hits
10. [https://auptimate.com/spv-solutions](https://auptimate.com/spv-solutions) — `en`, 626 tokens, 0 env hits
11. [https://auptimate.com/products](https://auptimate.com/products) — `en`, 626 tokens, 0 env hits
12. [https://auptimate.com/products/founder-spv](https://auptimate.com/products/founder-spv) — `en`, 661 tokens, 0 env hits
13. [https://auptimate.com/resources/feature-update-share-your-deal](https://auptimate.com/resources/feature-update-share-your-deal) — `en`, 657 tokens, 1 env hits — keywords: `natural`×1
14. [https://auptimate.com/products/nova-fund-in-a-box](https://auptimate.com/products/nova-fund-in-a-box) — `en`, 733 tokens, 0 env hits
15. [https://auptimate.com/products/fund-administration](https://auptimate.com/products/fund-administration) — `en`, 755 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 4
- `sustainability` × 2
- `climate` × 2
- `environmental` × 2
- `energy` × 1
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
