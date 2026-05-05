# Word Count Report: https://notablecap.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 23,086
- **env_word_count:** 30
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://notablecap.com/](https://notablecap.com/)

## Sources cited (pages crawled)

1. [https://notablecap.com/](https://notablecap.com/) — `en`, 915 tokens, 0 env hits
2. [https://notablecap.com/about-us](https://notablecap.com/about-us) — `en`, 93 tokens, 0 env hits
3. [https://notablecap.com/approach](https://notablecap.com/approach) — `en`, 246 tokens, 0 env hits
4. [https://notablecap.com/content](https://notablecap.com/content) — `en`, 568 tokens, 0 env hits
5. [https://notablecap.com/ccpa-request-form](https://notablecap.com/ccpa-request-form) — `en`, 115 tokens, 0 env hits
6. [https://notablecap.com/n1](https://notablecap.com/n1) — `en`, 194 tokens, 0 env hits
7. [https://notablecap.com/companies](https://notablecap.com/companies) — `en`, 7,154 tokens, 13 env hits — keywords: `environment`×5, `environments`×3, `energy`×2, `waste`×2, `carbon`×1
8. [https://notablecap.com/team](https://notablecap.com/team) — `en`, 198 tokens, 0 env hits
9. [https://notablecap.com/year-in-review/2024](https://notablecap.com/year-in-review/2024) — `en`, 961 tokens, 1 env hits — keywords: `environments`×1
10. [https://notablecap.com/search](https://notablecap.com/search) — `en`, 116 tokens, 0 env hits
11. [https://notablecap.com/next-gen](https://notablecap.com/next-gen) — `en`, 568 tokens, 0 env hits
12. [https://notablecap.com/2025-year-in-review](https://notablecap.com/2025-year-in-review) — `en`, 1,575 tokens, 1 env hits — keywords: `environments`×1
13. [https://notablecap.com/prosumer-ai-40](https://notablecap.com/prosumer-ai-40) — `en`, 2,780 tokens, 1 env hits — keywords: `natural`×1
14. [https://notablecap.com/content?19eed6b1_page=2](https://notablecap.com/content?19eed6b1_page=2) — `en`, 421 tokens, 0 env hits
15. [https://notablecap.com/companies?073528e9_page=2](https://notablecap.com/companies?073528e9_page=2) — `en`, 7,182 tokens, 14 env hits — keywords: `environment`×5, `energy`×4, `environments`×2, `waste`×2, `carbon`×1

## Env-word breakdown (matched, in original language)

- `environment` × 10
- `environments` × 7
- `energy` × 6
- `waste` × 4
- `carbon` × 2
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
