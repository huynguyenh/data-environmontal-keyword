# Word Count Report: https://www.mantappu.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,432
- **env_word_count:** 25
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://mantappu.com/](https://mantappu.com/)

## Sources cited (pages crawled)

1. [https://mantappu.com/](https://mantappu.com/) — `en`, 376 tokens, 0 env hits
2. [https://mantappu.com/about](https://mantappu.com/about) — `en`, 279 tokens, 0 env hits
3. [https://mantappu.com/2024/05/07/the-dami-mission-sekte-sesat](https://mantappu.com/2024/05/07/the-dami-mission-sekte-sesat) — `id`, 1,127 tokens, 0 env hits
4. [https://mantappu.com/glxssy](https://mantappu.com/glxssy) — `en`, 56 tokens, 0 env hits
5. [https://mantappu.com/news-list](https://mantappu.com/news-list) — `mixed`, 197 tokens, 0 env hits
6. [https://mantappu.com/insiders](https://mantappu.com/insiders) — `id`, 342 tokens, 0 env hits
7. [https://mantappu.com/blog](https://mantappu.com/blog) — `id`, 428 tokens, 0 env hits
8. [https://mantappu.com/talents](https://mantappu.com/talents) — `en`, 80 tokens, 0 env hits
9. [https://mantappu.com/mantappu-academy](https://mantappu.com/mantappu-academy) — `mixed`, 40 tokens, 0 env hits
10. [https://mantappu.com/insider/mantappu-corp-terima-company-visit-ceds-ui](https://mantappu.com/insider/mantappu-corp-terima-company-visit-ceds-ui) — `id`, 720 tokens, 0 env hits
11. [https://mantappu.com/2023/03/25/erika-ebisawa-kanguru-australia](https://mantappu.com/2023/03/25/erika-ebisawa-kanguru-australia) — `id`, 941 tokens, 0 env hits
12. [https://mantappu.com/2022/10/11/erika-ebisawa-ex-member-jkt-48-yang-jadi-content-creator](https://mantappu.com/2022/10/11/erika-ebisawa-ex-member-jkt-48-yang-jadi-content-creator) — `id`, 552 tokens, 0 env hits
13. [https://mantappu.com/2023/05/15/keluarga-ekida-dan-fahan](https://mantappu.com/2023/05/15/keluarga-ekida-dan-fahan) — `id`, 954 tokens, 0 env hits
14. [https://mantappu.com/2023/05/13/rahasia-ekida-rehan-farhan-firmansyah](https://mantappu.com/2023/05/13/rahasia-ekida-rehan-farhan-firmansyah) — `id`, 1,199 tokens, 0 env hits
15. [https://mantappu.com/2023/05/03/tomo-kembali-watersports-trans-studio](https://mantappu.com/2023/05/03/tomo-kembali-watersports-trans-studio) — `id`, 1,141 tokens, 25 env hits — keywords: `watersports`×14, `air`×7, `wasteland`×3, `water`×1

## Env-word breakdown (matched, in original language)

- `watersports` × 14
- `air` × 7
- `wasteland` × 3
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
