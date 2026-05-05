# Word Count Report: https://thescaleupaccelerator.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,381
- **env_word_count:** 5
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://thescaleupaccelerator.com/](https://thescaleupaccelerator.com/)

## Sources cited (pages crawled)

1. [https://thescaleupaccelerator.com/](https://thescaleupaccelerator.com/) — `en`, 4,509 tokens, 0 env hits
2. [https://thescaleupaccelerator.com/scaleups](https://thescaleupaccelerator.com/scaleups) — `en`, 692 tokens, 4 env hits — keywords: `energy`×2, `water`×1, `environment`×1
3. [https://thescaleupaccelerator.com/?page_id=121](https://thescaleupaccelerator.com/?page_id=121) — `?`, 0 tokens, 0 env hits
4. [https://thescaleupaccelerator.com/blog](https://thescaleupaccelerator.com/blog) — `en`, 172 tokens, 0 env hits
5. [https://thescaleupaccelerator.com/videos](https://thescaleupaccelerator.com/videos) — `en`, 445 tokens, 0 env hits
6. [https://thescaleupaccelerator.com/overview-of-programme](https://thescaleupaccelerator.com/overview-of-programme) — `en`, 17 tokens, 0 env hits
7. [https://thescaleupaccelerator.com/as-a-founder-7-simple-steps-to-help-you-hire-better-people](https://thescaleupaccelerator.com/as-a-founder-7-simple-steps-to-help-you-hire-better-people) — `en`, 1,108 tokens, 0 env hits
8. [https://thescaleupaccelerator.com/navigating-the-vc-landscape-the-scaleup-accelerator](https://thescaleupaccelerator.com/navigating-the-vc-landscape-the-scaleup-accelerator) — `en`, 588 tokens, 0 env hits
9. [https://thescaleupaccelerator.com/5-key-things-to-prepare-for-vc-funding](https://thescaleupaccelerator.com/5-key-things-to-prepare-for-vc-funding) — `en`, 1,450 tokens, 0 env hits
10. [https://thescaleupaccelerator.com/why-2021-is-a-great-time-to-grow](https://thescaleupaccelerator.com/why-2021-is-a-great-time-to-grow) — `en`, 732 tokens, 1 env hits — keywords: `environment`×1
11. [https://thescaleupaccelerator.com/the-difference-between-seed-series-a](https://thescaleupaccelerator.com/the-difference-between-seed-series-a) — `en`, 872 tokens, 0 env hits
12. [https://thescaleupaccelerator.com/mistakes-to-avoid-when-raising-series-a-vc-funding](https://thescaleupaccelerator.com/mistakes-to-avoid-when-raising-series-a-vc-funding) — `en`, 1,057 tokens, 0 env hits
13. [https://thescaleupaccelerator.com/how-do-you-know-if-your-business-is-ready-for-series-a-funding](https://thescaleupaccelerator.com/how-do-you-know-if-your-business-is-ready-for-series-a-funding) — `en`, 551 tokens, 0 env hits
14. [https://thescaleupaccelerator.com/sample-page](https://thescaleupaccelerator.com/sample-page) — `en`, 171 tokens, 0 env hits
15. [https://thescaleupaccelerator.com/videos/how-to-prepare-for-vc-funding](https://thescaleupaccelerator.com/videos/how-to-prepare-for-vc-funding) — `en`, 17 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environment` × 2
- `water` × 1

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
