# Word Count Report: https://www.chaosvc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,066
- **env_word_count:** 6
- **env_orientation_raw:** 0.20%

## Multi-language alternates declared by site

- `en` → [https://chaosvc.com/](https://chaosvc.com/)

## Sources cited (pages crawled)

1. [https://chaosvc.com/](https://chaosvc.com/) — `en`, 102 tokens, 0 env hits
2. [https://chaosvc.com/about-us](https://chaosvc.com/about-us) — `en`, 186 tokens, 0 env hits
3. [https://chaosvc.com/z-about-our-company](https://chaosvc.com/z-about-our-company) — `en`, 208 tokens, 0 env hits
4. [https://chaosvc.com/z-about-us](https://chaosvc.com/z-about-us) — `en`, 289 tokens, 0 env hits
5. [https://chaosvc.com/investments](https://chaosvc.com/investments) — `en`, 1,256 tokens, 6 env hits — keywords: `energy`×2, `environment`×1, `rechargeable`×1, `solar`×1, `natural`×1
6. [https://chaosvc.com/team](https://chaosvc.com/team) — `mixed`, 17 tokens, 0 env hits
7. [https://chaosvc.com/z-service-tables](https://chaosvc.com/z-service-tables) — `en`, 122 tokens, 0 env hits
8. [https://chaosvc.com/z-services](https://chaosvc.com/z-services) — `en`, 209 tokens, 0 env hits
9. [https://chaosvc.com/z-sample-page](https://chaosvc.com/z-sample-page) — `en`, 165 tokens, 0 env hits
10. [https://chaosvc.com/z-portfolio/z-with-text/two-columns-grid](https://chaosvc.com/z-portfolio/z-with-text/two-columns-grid) — `en`, 68 tokens, 0 env hits
11. [https://chaosvc.com/z-portfolio/z-with-text/three-columns-grid](https://chaosvc.com/z-portfolio/z-with-text/three-columns-grid) — `en`, 94 tokens, 0 env hits
12. [https://chaosvc.com/z-portfolio/z-with-text/z-four-columns-grid](https://chaosvc.com/z-portfolio/z-with-text/z-four-columns-grid) — `en`, 94 tokens, 0 env hits
13. [https://chaosvc.com/z-portfolio/z-gallery-style/z-two-columns-grid-2](https://chaosvc.com/z-portfolio/z-gallery-style/z-two-columns-grid-2) — `en`, 68 tokens, 0 env hits
14. [https://chaosvc.com/z-portfolio/z-gallery-style/z-three-columns-grid-2](https://chaosvc.com/z-portfolio/z-gallery-style/z-three-columns-grid-2) — `en`, 94 tokens, 0 env hits
15. [https://chaosvc.com/z-portfolio/z-gallery-style/z-four-columns-grid-2](https://chaosvc.com/z-portfolio/z-gallery-style/z-four-columns-grid-2) — `en`, 94 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `environment` × 1
- `rechargeable` × 1
- `solar` × 1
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
