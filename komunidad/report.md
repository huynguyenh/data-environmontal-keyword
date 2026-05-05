# Word Count Report: https://www.komunidad.global

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,804
- **env_word_count:** 208
- **env_orientation_raw:** 2.12%

## Multi-language alternates declared by site

- `en` → [https://komunidad.global/](https://komunidad.global/)

## Sources cited (pages crawled)

1. [https://komunidad.global/](https://komunidad.global/) — `en`, 805 tokens, 53 env hits — keywords: `climate`×32, `sustainability`×8, `environmental`×5, `emissions`×2, `carbon`×2, `sustainable`×2, `energy`×1, `environment`×1
2. [https://komunidad.global/about](https://komunidad.global/about) — `en`, 1,249 tokens, 67 env hits — keywords: `climate`×39, `sustainability`×15, `environmental`×8, `emissions`×1, `environment`×1, `waste`×1, `water`×1, `sustainable`×1
3. [https://komunidad.global/platform](https://komunidad.global/platform) — `en`, 776 tokens, 32 env hits — keywords: `climate`×12, `carbon`×6, `environmental`×6, `sustainability`×4, `natural`×2, `emissions`×1, `energy`×1
4. [https://komunidad.global/hub](https://komunidad.global/hub) — `en`, 321 tokens, 4 env hits — keywords: `climate`×3, `sustainable`×1
5. [https://komunidad.global/sectors](https://komunidad.global/sectors) — `en`, 597 tokens, 20 env hits — keywords: `climate`×7, `environmental`×6, `sustainability`×4, `energy`×2, `sustainable`×1
6. [https://komunidad.global/news-and-insights](https://komunidad.global/news-and-insights) — `en`, 77 tokens, 1 env hits — keywords: `climate`×1
7. [https://komunidad.global/demo](https://komunidad.global/demo) — `en`, 82 tokens, 2 env hits — keywords: `climate`×2
8. [https://komunidad.global/ph-curbeet-terms-and-conditions](https://komunidad.global/ph-curbeet-terms-and-conditions) — `en`, 1,933 tokens, 3 env hits — keywords: `climate`×2, `natural`×1
9. [https://komunidad.global/ph-curbeet-privacy-policy](https://komunidad.global/ph-curbeet-privacy-policy) — `en`, 2,142 tokens, 3 env hits — keywords: `natural`×1, `environment`×1, `climate`×1
10. [https://komunidad.global/ph-curbeet-data](https://komunidad.global/ph-curbeet-data) — `en`, 913 tokens, 7 env hits — keywords: `air`×4, `natural`×1, `waters`×1, `climate`×1
11. [https://komunidad.global/ph-curbeet-ai](https://komunidad.global/ph-curbeet-ai) — `en`, 205 tokens, 1 env hits — keywords: `climate`×1
12. [https://komunidad.global/tutorials-and-resources](https://komunidad.global/tutorials-and-resources) — `en`, 79 tokens, 1 env hits — keywords: `climate`×1
13. [https://komunidad.global/databourg](https://komunidad.global/databourg) — `en`, 355 tokens, 7 env hits — keywords: `climate`×4, `environmental`×3
14. [https://komunidad.global/sectors?d0e90ee8_page=2](https://komunidad.global/sectors?d0e90ee8_page=2) — `en`, 193 tokens, 6 env hits — keywords: `climate`×2, `environmental`×2, `sustainability`×1, `energy`×1
15. [https://komunidad.global/news-and-insights?e7d7ddc3_page=2](https://komunidad.global/news-and-insights?e7d7ddc3_page=2) — `en`, 77 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `climate` × 109
- `sustainability` × 32
- `environmental` × 30
- `carbon` × 8
- `energy` × 5
- `sustainable` × 5
- `natural` × 5
- `emissions` × 4
- `air` × 4
- `environment` × 3
- `waste` × 1
- `water` × 1
- `waters` × 1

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
