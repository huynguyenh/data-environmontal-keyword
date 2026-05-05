# Word Count Report: https://www.palmersquarecap.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 9
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,886
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://palmersquarecap.com/](https://palmersquarecap.com/)

## Sources cited (pages crawled)

1. [https://palmersquarecap.com/](https://palmersquarecap.com/) — `en`, 526 tokens, 0 env hits
2. [https://palmersquarecap.com/about](https://palmersquarecap.com/about) — `en`, 2,470 tokens, 1 env hits — keywords: `environmental`×1
3. [https://palmersquarecap.com/private-funds-customized-investment-solutions](https://palmersquarecap.com/private-funds-customized-investment-solutions) — `en`, 834 tokens, 0 env hits
4. [https://palmersquarecap.com/clo-indices/palmer-square-eur-clo-senior-debt-index](https://palmersquarecap.com/clo-indices/palmer-square-eur-clo-senior-debt-index) — `en`, 889 tokens, 0 env hits
5. [https://palmersquarecap.com/clo-indices/palmer-square-clo-debt-index](https://palmersquarecap.com/clo-indices/palmer-square-clo-debt-index) — `en`, 789 tokens, 0 env hits
6. [https://palmersquarecap.com/doccenter/f19a7dd7943b4ec1a81e03c8553b8b1a](https://palmersquarecap.com/doccenter/f19a7dd7943b4ec1a81e03c8553b8b1a) — `?`, 0 tokens, 0 env hits
7. [https://palmersquarecap.com/clo-indices/palmer-square-clo-senior-debt-index](https://palmersquarecap.com/clo-indices/palmer-square-clo-senior-debt-index) — `en`, 803 tokens, 0 env hits
8. [https://palmersquarecap.com/account/forgot-password](https://palmersquarecap.com/account/forgot-password) — `en`, 446 tokens, 0 env hits
9. [https://palmersquarecap.com/corporate-structured-credit](https://palmersquarecap.com/corporate-structured-credit) — `?`, 0 tokens, 0 env hits
10. [https://palmersquarecap.com/doccenter/86f1c80c1dae4b14a74bd3bc3bdd23f0](https://palmersquarecap.com/doccenter/86f1c80c1dae4b14a74bd3bc3bdd23f0) — `?`, 0 tokens, 0 env hits
11. [https://palmersquarecap.com/clo-indices/palmer-square-eur-clo-debt-index](https://palmersquarecap.com/clo-indices/palmer-square-eur-clo-debt-index) — `en`, 875 tokens, 0 env hits
12. [https://palmersquarecap.com/news](https://palmersquarecap.com/news) — `en`, 1,254 tokens, 0 env hits
13. [https://palmersquarecap.com/doccenter/57546b735919491d9e5e4edd77aa018b](https://palmersquarecap.com/doccenter/57546b735919491d9e5e4edd77aa018b) — `?`, 0 tokens, 0 env hits
14. [https://palmersquarecap.com/doccenter/4a4e3c39d7e1404b996f5fc69628b1f7](https://palmersquarecap.com/doccenter/4a4e3c39d7e1404b996f5fc69628b1f7) — `?`, 0 tokens, 0 env hits
15. [https://palmersquarecap.com/doccenter/9dc3046e754f495c9ece545d90d6c57b](https://palmersquarecap.com/doccenter/9dc3046e754f495c9ece545d90d6c57b) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 1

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
