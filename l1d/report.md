# Word Count Report: https://l1d.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 7,431
- **env_word_count:** 3
- **env_orientation_raw:** 0.04%

## Sources cited (pages crawled)

1. [https://l1d.com/](https://l1d.com/) — `en`, 91 tokens, 0 env hits
2. [https://l1d.com/regulatory-information](https://l1d.com/regulatory-information) — `en`, 1,452 tokens, 0 env hits
3. [https://l1d.com/founders](https://l1d.com/founders) — `en`, 97 tokens, 0 env hits
4. [https://l1d.com/investors](https://l1d.com/investors) — `en`, 259 tokens, 0 env hits
5. [https://l1d.com/fadp](https://l1d.com/fadp) — `en`, 2,328 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
6. [https://l1d.com/registration-bern](https://l1d.com/registration-bern) — `en`, 32 tokens, 0 env hits
7. [https://l1d.com/registration-basel](https://l1d.com/registration-basel) — `en`, 32 tokens, 0 env hits
8. [https://l1d.com/registration-zurich](https://l1d.com/registration-zurich) — `en`, 32 tokens, 0 env hits
9. [https://l1d.com/unsubscribe](https://l1d.com/unsubscribe) — `en`, 35 tokens, 0 env hits
10. [https://l1d.com/team](https://l1d.com/team) — `en`, 78 tokens, 0 env hits
11. [https://l1d.com/symposium-2025](https://l1d.com/symposium-2025) — `de`, 1,001 tokens, 0 env hits
12. [https://l1d.com/symposium-2026](https://l1d.com/symposium-2026) — `de`, 1,001 tokens, 0 env hits
13. [https://l1d.com/L1D_cube_instructions](https://l1d.com/L1D_cube_instructions) — `en`, 651 tokens, 0 env hits
14. [https://l1d.com/social-media-guidelines](https://l1d.com/social-media-guidelines) — `en`, 335 tokens, 1 env hits — keywords: `environment`×1
15. [https://l1d.com/summit-2024](https://l1d.com/summit-2024) — `en`, 7 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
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
