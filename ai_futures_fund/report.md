# Word Count Report: https://labs.google/aifuturesfund

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,828
- **env_word_count:** 7
- **env_orientation_raw:** 0.14%

## Multi-language alternates declared by site

- `en` → [https://labs.google/aifuturesfund](https://labs.google/aifuturesfund)

## Sources cited (pages crawled)

1. [https://labs.google/aifuturesfund](https://labs.google/aifuturesfund) — `en`, 635 tokens, 0 env hits
2. [https://labs.google/about](https://labs.google/about) — `en`, 222 tokens, 0 env hits
3. [https://labs.google/flow/about](https://labs.google/flow/about) — `en`, 379 tokens, 0 env hits
4. [https://labs.google/flow/tv/short-films?utm_source=flow-about&utm_medium=web&utm_campaign=launch](https://labs.google/flow/tv/short-films?utm_source=flow-about&utm_medium=web&utm_campaign=launch) — `en`, 10 tokens, 0 env hits
5. [https://labs.google/flow/tv?utm_source=flow-about&utm_medium=web&utm_campaign=launch](https://labs.google/flow/tv?utm_source=flow-about&utm_medium=web&utm_campaign=launch) — `en`, 25 tokens, 0 env hits
6. [https://labs.google/experiments](https://labs.google/experiments) — `en`, 234 tokens, 2 env hits — keywords: `natural`×2
7. [https://labs.google/community](https://labs.google/community) — `en`, 540 tokens, 1 env hits — keywords: `natural`×1
8. [https://labs.google/sessions](https://labs.google/sessions) — `en`, 983 tokens, 0 env hits
9. [https://labs.google/](https://labs.google/) — `en`, 1,089 tokens, 3 env hits — keywords: `natural`×3
10. [https://labs.google/disco](https://labs.google/disco) — `en`, 93 tokens, 1 env hits — keywords: `solar`×1
11. [https://labs.google/cc/auth-response](https://labs.google/cc/auth-response) — `en`, 8 tokens, 0 env hits
12. [https://labs.google/cc](https://labs.google/cc) — `en`, 588 tokens, 0 env hits
13. [https://labs.google/code/:after](https://labs.google/code/:after) — `en`, 12 tokens, 0 env hits
14. [https://labs.google/colabtrustedtester](https://labs.google/colabtrustedtester) — `en`, 5 tokens, 0 env hits
15. [https://labs.google/colab-trusted-tester](https://labs.google/colab-trusted-tester) — `en`, 5 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 6
- `solar` × 1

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
