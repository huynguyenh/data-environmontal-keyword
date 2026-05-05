# Word Count Report: https://www.88tuition.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 29,620
- **env_word_count:** 56
- **env_orientation_raw:** 0.19%

## Multi-language alternates declared by site

- `en` → [https://88tuition.com/](https://88tuition.com/)

## Sources cited (pages crawled)

1. [https://88tuition.com/](https://88tuition.com/) — `en`, 399 tokens, 0 env hits
2. [https://88tuition.com/about-us](https://88tuition.com/about-us) — `en`, 341 tokens, 0 env hits
3. [https://88tuition.com/tutorials](https://88tuition.com/tutorials) — `en`, 6,681 tokens, 7 env hits — keywords: `energy`×4, `water`×3
4. [https://88tuition.com/course/online-chinese-tuition](https://88tuition.com/course/online-chinese-tuition) — `en`, 2,116 tokens, 0 env hits
5. [https://88tuition.com/course/primary-4](https://88tuition.com/course/primary-4) — `en`, 863 tokens, 2 env hits — keywords: `energy`×2
6. [https://88tuition.com/{{blogCategories[0].link}}](https://88tuition.com/{{blogCategories[0].link}}) — `en`, 159 tokens, 0 env hits
7. [https://88tuition.com/teachers](https://88tuition.com/teachers) — `en`, 379 tokens, 0 env hits
8. [https://88tuition.com/testimonials](https://88tuition.com/testimonials) — `en`, 5,810 tokens, 5 env hits — keywords: `sustainable`×2, `waterway`×2, `waste`×1
9. [https://88tuition.com/library](https://88tuition.com/library) — `en`, 969 tokens, 7 env hits — keywords: `energy`×4, `water`×1, `conservation`×1, `air`×1
10. [https://88tuition.com/course](https://88tuition.com/course) — `en`, 7,570 tokens, 30 env hits — keywords: `environment`×8, `energy`×8, `water`×4, `natural`×4, `environments`×4, `waste`×2
11. [https://88tuition.com/course/secondary-2](https://88tuition.com/course/secondary-2) — `en`, 856 tokens, 0 env hits
12. [https://88tuition.com/{{blogCategories[1].link}}](https://88tuition.com/{{blogCategories[1].link}}) — `en`, 159 tokens, 0 env hits
13. [https://88tuition.com/course/secondary-1](https://88tuition.com/course/secondary-1) — `en`, 809 tokens, 0 env hits
14. [https://88tuition.com/course/online-maths-tuition](https://88tuition.com/course/online-maths-tuition) — `en`, 2,130 tokens, 5 env hits — keywords: `environment`×3, `waste`×2
15. [https://88tuition.com/psle-signup](https://88tuition.com/psle-signup) — `en`, 379 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 18
- `environment` × 11
- `water` × 8
- `waste` × 5
- `natural` × 4
- `environments` × 4
- `sustainable` × 2
- `waterway` × 2
- `conservation` × 1
- `air` × 1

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
