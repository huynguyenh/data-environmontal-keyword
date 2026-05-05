# Word Count Report: https://www.alphaleonispartners.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,742
- **env_word_count:** 4
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://alphaleonispartners.com/](https://alphaleonispartners.com/)

## Sources cited (pages crawled)

1. [https://alphaleonispartners.com/](https://alphaleonispartners.com/) — `en`, 348 tokens, 0 env hits
2. [https://alphaleonispartners.com/about](https://alphaleonispartners.com/about) — `en`, 508 tokens, 1 env hits — keywords: `preserve`×1
3. [https://alphaleonispartners.com/missioneconomy](https://alphaleonispartners.com/missioneconomy) — `en`, 723 tokens, 1 env hits — keywords: `pollution`×1
4. [https://alphaleonispartners.com/services](https://alphaleonispartners.com/services) — `en`, 399 tokens, 0 env hits
5. [https://alphaleonispartners.com/sfdr](https://alphaleonispartners.com/sfdr) — `en`, 274 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://alphaleonispartners.com/regulatory-information](https://alphaleonispartners.com/regulatory-information) — `en`, 439 tokens, 0 env hits
7. [https://alphaleonispartners.com/team](https://alphaleonispartners.com/team) — `en`, 306 tokens, 0 env hits
8. [https://alphaleonispartners.com/relatient-new-platform-launch-to-drive-us-healthcare](https://alphaleonispartners.com/relatient-new-platform-launch-to-drive-us-healthcare) — `en`, 358 tokens, 0 env hits
9. [https://alphaleonispartners.com/under-construction](https://alphaleonispartners.com/under-construction) — `en`, 263 tokens, 0 env hits
10. [https://alphaleonispartners.com/navigating-the-ai-revolution-the-path-to-transformative-future](https://alphaleonispartners.com/navigating-the-ai-revolution-the-path-to-transformative-future) — `en`, 270 tokens, 0 env hits
11. [https://alphaleonispartners.com/successful-management-transition-at-easypark](https://alphaleonispartners.com/successful-management-transition-at-easypark) — `en`, 380 tokens, 0 env hits
12. [https://alphaleonispartners.com/chugging-along-at-visma](https://alphaleonispartners.com/chugging-along-at-visma) — `en`, 373 tokens, 0 env hits
13. [https://alphaleonispartners.com/kappa-acquired-by-balchem-corppround-2](https://alphaleonispartners.com/kappa-acquired-by-balchem-corppround-2) — `en`, 372 tokens, 0 env hits
14. [https://alphaleonispartners.com/bolttech-seriesb-upround](https://alphaleonispartners.com/bolttech-seriesb-upround) — `en`, 355 tokens, 1 env hits — keywords: `environments`×1
15. [https://alphaleonispartners.com/bolttech-again-recognized-as-leading-innovator](https://alphaleonispartners.com/bolttech-again-recognized-as-leading-innovator) — `en`, 374 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `preserve` × 1
- `pollution` × 1
- `sustainable` × 1
- `environments` × 1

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
