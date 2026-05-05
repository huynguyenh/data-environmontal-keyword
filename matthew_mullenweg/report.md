# Word Count Report: https://www.ma.tt

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 17,825
- **env_word_count:** 11
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://ma.tt/](https://ma.tt/)

## Sources cited (pages crawled)

1. [https://ma.tt/](https://ma.tt/) — `en`, 4,502 tokens, 2 env hits — keywords: `water`×1, `preserved`×1
2. [https://ma.tt/about](https://ma.tt/about) — `en`, 1,576 tokens, 2 env hits — keywords: `solar`×1, `water`×1
3. [https://ma.tt/2026/03/selling-your-company](https://ma.tt/2026/03/selling-your-company) — `en`, 501 tokens, 0 env hits
4. [https://ma.tt/2026/03/hov](https://ma.tt/2026/03/hov) — `en`, 177 tokens, 0 env hits
5. [https://ma.tt/2026/03/mesh](https://ma.tt/2026/03/mesh) — `en`, 148 tokens, 0 env hits
6. [https://ma.tt/2026/04/easter-thoughts](https://ma.tt/2026/04/easter-thoughts) — `en`, 563 tokens, 0 env hits
7. [https://ma.tt/2025/06/clay](https://ma.tt/2025/06/clay) — `en`, 308 tokens, 0 env hits
8. [https://ma.tt/2026/04/theopensource](https://ma.tt/2026/04/theopensource) — `en`, 130 tokens, 0 env hits
9. [https://ma.tt/2026/04/pedro-franceschi](https://ma.tt/2026/04/pedro-franceschi) — `en`, 90 tokens, 0 env hits
10. [https://ma.tt/2026/03/stockfish](https://ma.tt/2026/03/stockfish) — `en`, 89 tokens, 0 env hits
11. [https://ma.tt/page/2](https://ma.tt/page/2) — `en`, 5,712 tokens, 6 env hits — keywords: `energy`×2, `environments`×1, `preserving`×1, `waste`×1, `water`×1
12. [https://ma.tt/2026/03/community-antibodies](https://ma.tt/2026/03/community-antibodies) — `en`, 361 tokens, 0 env hits
13. [https://ma.tt/2026/04/taxonomist](https://ma.tt/2026/04/taxonomist) — `en`, 1,712 tokens, 0 env hits
14. [https://ma.tt/2026/03/bay-relighting](https://ma.tt/2026/03/bay-relighting) — `en`, 457 tokens, 1 env hits — keywords: `water`×1
15. [https://ma.tt/2026/04/emdash-feedback](https://ma.tt/2026/04/emdash-feedback) — `en`, 1,499 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 4
- `energy` × 2
- `preserved` × 1
- `solar` × 1
- `environments` × 1
- `preserving` × 1
- `waste` × 1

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
