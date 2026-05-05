# Word Count Report: https://www.01vc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** zh-cn
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,590
- **env_word_count:** 17
- **env_orientation_raw:** 0.22%

## Sources cited (pages crawled)

1. [https://01vc.com/](https://01vc.com/) — `zh-cn`, 105 tokens, 0 env hits
2. [https://01vc.com/en](https://01vc.com/en) — `en`, 1,720 tokens, 5 env hits — keywords: `waste`×2, `recycling`×1, `energy`×1, `environments`×1
3. [https://01vc.com/team](https://01vc.com/team) — `zh-cn`, 44 tokens, 0 env hits
4. [https://01vc.com/index.html](https://01vc.com/index.html) — `zh-cn`, 105 tokens, 0 env hits
5. [https://01vc.com/portfolio](https://01vc.com/portfolio) — `zh-cn`, 284 tokens, 0 env hits
6. [https://01vc.com/en/portfolio](https://01vc.com/en/portfolio) — `en`, 4,239 tokens, 11 env hits — keywords: `energy`×4, `environments`×4, `air`×2, `environment`×1
7. [https://01vc.com/en/team](https://01vc.com/en/team) — `en`, 710 tokens, 1 env hits — keywords: `waterhouse`×1
8. [https://01vc.com/en/insights](https://01vc.com/en/insights) — `en`, 268 tokens, 0 env hits
9. [https://01vc.com/en/insight/tech-products-going-global.html](https://01vc.com/en/insight/tech-products-going-global.html) — `en`, 19 tokens, 0 env hits
10. [https://01vc.com/en/insight/china-venture-capital-landscape.html](https://01vc.com/en/insight/china-venture-capital-landscape.html) — `en`, 11 tokens, 0 env hits
11. [https://01vc.com/en/insight/chinas-exports-to-us-drop-asean-overtakes-as-top-market.html](https://01vc.com/en/insight/chinas-exports-to-us-drop-asean-overtakes-as-top-market.html) — `en`, 19 tokens, 0 env hits
12. [https://01vc.com/en/insight/opportunities-and-challenges-in-the-globalization-path-of-made-in-china-innovated-in-china-companies.html](https://01vc.com/en/insight/opportunities-and-challenges-in-the-globalization-path-of-made-in-china-innovated-in-china-companies.html) — `en`, 18 tokens, 0 env hits
13. [https://01vc.com/en/insight/accelerating-embodied-intelligence-with-multimodal-data.html](https://01vc.com/en/insight/accelerating-embodied-intelligence-with-multimodal-data.html) — `en`, 13 tokens, 0 env hits
14. [https://01vc.com/en/insight/rethinking-the-trade-war-how-the-best-cross-border-companies-are-turning-headwinds-into-tailwinds.html](https://01vc.com/en/insight/rethinking-the-trade-war-how-the-best-cross-border-companies-are-turning-headwinds-into-tailwinds.html) — `en`, 21 tokens, 0 env hits
15. [https://01vc.com/en/insight/the-case-for-venture-capital-in-china.html](https://01vc.com/en/insight/the-case-for-venture-capital-in-china.html) — `en`, 14 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `environments` × 5
- `waste` × 2
- `air` × 2
- `recycling` × 1
- `environment` × 1
- `waterhouse` × 1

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
