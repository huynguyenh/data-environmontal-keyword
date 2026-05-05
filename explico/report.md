# Word Count Report: https://www.explico.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,168
- **env_word_count:** 47
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://explico.sg/](https://explico.sg/)

## Sources cited (pages crawled)

1. [https://explico.sg/](https://explico.sg/) — `en`, 381 tokens, 3 env hits — keywords: `environments`×3
2. [https://explico.sg/about](https://explico.sg/about) — `en`, 439 tokens, 0 env hits
3. [https://explico.sg/products/smartclass](https://explico.sg/products/smartclass) — `en`, 453 tokens, 0 env hits
4. [https://explico.sg/psle-exam/primary/primary-3](https://explico.sg/psle-exam/primary/primary-3) — `en`, 917 tokens, 1 env hits — keywords: `environment`×1
5. [https://explico.sg/primary-psle-exam/primary-4/maths](https://explico.sg/primary-psle-exam/primary-4/maths) — `en`, 1,027 tokens, 0 env hits
6. [https://explico.sg/primary-psle-exam/primary-5/science](https://explico.sg/primary-psle-exam/primary-5/science) — `en`, 1,286 tokens, 11 env hits — keywords: `water`×6, `energy`×4, `conservation`×1
7. [https://explico.sg/primary-psle-exam/primary-2/maths](https://explico.sg/primary-psle-exam/primary-2/maths) — `en`, 974 tokens, 0 env hits
8. [https://explico.sg/primary-psle-exam/primary-3/maths](https://explico.sg/primary-psle-exam/primary-3/maths) — `en`, 1,047 tokens, 4 env hits — keywords: `environment`×3, `environments`×1
9. [https://explico.sg/our-team](https://explico.sg/our-team) — `en`, 2,070 tokens, 3 env hits — keywords: `wasted`×1, `environmental`×1, `environments`×1
10. [https://explico.sg/psle-exam-preparation/tips](https://explico.sg/psle-exam-preparation/tips) — `en`, 1,156 tokens, 4 env hits — keywords: `energy`×3, `environment`×1
11. [https://explico.sg/primary-psle-exam/primary-2/english](https://explico.sg/primary-psle-exam/primary-2/english) — `en`, 1,320 tokens, 2 env hits — keywords: `environment`×2
12. [https://explico.sg/primary-psle-exam/primary-6/english](https://explico.sg/primary-psle-exam/primary-6/english) — `en`, 1,058 tokens, 1 env hits — keywords: `environment`×1
13. [https://explico.sg/primary-psle-exam/primary-3/english](https://explico.sg/primary-psle-exam/primary-3/english) — `en`, 966 tokens, 1 env hits — keywords: `environments`×1
14. [https://explico.sg/psle-exam/primary/primary-4](https://explico.sg/psle-exam/primary/primary-4) — `en`, 859 tokens, 2 env hits — keywords: `natural`×1, `environment`×1
15. [https://explico.sg/psle-exam-preparation/syllabus](https://explico.sg/psle-exam-preparation/syllabus) — `en`, 1,215 tokens, 15 env hits — keywords: `energy`×8, `conservation`×2, `environment`×2, `ecology`×1, `sustainable`×1, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `energy` × 15
- `environment` × 11
- `environments` × 6
- `water` × 6
- `conservation` × 3
- `wasted` × 1
- `environmental` × 1
- `natural` × 1
- `ecology` × 1
- `sustainable` × 1
- `sustainability` × 1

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
