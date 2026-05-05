# Word Count Report: https://iie.smu.edu.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,090
- **env_word_count:** 48
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://iie.smu.edu.sg/](https://iie.smu.edu.sg/)

## Sources cited (pages crawled)

1. [https://iie.smu.edu.sg/](https://iie.smu.edu.sg/) — `en`, 967 tokens, 2 env hits — keywords: `environment`×2
2. [https://iie.smu.edu.sg/about-us](https://iie.smu.edu.sg/about-us) — `en`, 427 tokens, 0 env hits
3. [https://iie.smu.edu.sg/ktc/technology-offers](https://iie.smu.edu.sg/ktc/technology-offers) — `en`, 958 tokens, 4 env hits — keywords: `environments`×2, `natural`×1, `air`×1
4. [https://iie.smu.edu.sg/our-team](https://iie.smu.edu.sg/our-team) — `en`, 282 tokens, 0 env hits
5. [https://iie.smu.edu.sg/gii/partners](https://iie.smu.edu.sg/gii/partners) — `en`, 781 tokens, 2 env hits — keywords: `environments`×1, `environment`×1
6. [https://iie.smu.edu.sg/non-academic-programmes/student-entrepreneur-internship](https://iie.smu.edu.sg/non-academic-programmes/student-entrepreneur-internship) — `en`, 330 tokens, 0 env hits
7. [https://iie.smu.edu.sg/node/13546](https://iie.smu.edu.sg/node/13546) — `en`, 971 tokens, 1 env hits — keywords: `environment`×1
8. [https://iie.smu.edu.sg/news](https://iie.smu.edu.sg/news) — `en`, 9,725 tokens, 36 env hits — keywords: `sustainability`×6, `waste`×6, `sustainable`×4, `environment`×4, `water`×4, `climate`×3, `eco-friendly`×1, `emissions`×1, `air`×1, `environmental`×1, `watershed`×1, `recycled`×1, `recycling`×1, `natural`×1, `wastage`×1
9. [https://iie.smu.edu.sg/businessstudymission_siliconvalley](https://iie.smu.edu.sg/businessstudymission_siliconvalley) — `en`, 68 tokens, 0 env hits
10. [https://iie.smu.edu.sg/businessstudymission2016_atlanta](https://iie.smu.edu.sg/businessstudymission2016_atlanta) — `en`, 69 tokens, 0 env hits
11. [https://iie.smu.edu.sg/offerings](https://iie.smu.edu.sg/offerings) — `en`, 465 tokens, 1 env hits — keywords: `sustainability`×1
12. [https://iie.smu.edu.sg/non-academic-programmes/protege-vc](https://iie.smu.edu.sg/non-academic-programmes/protege-vc) — `en`, 317 tokens, 0 env hits
13. [https://iie.smu.edu.sg/resources/research](https://iie.smu.edu.sg/resources/research) — `?`, 0 tokens, 0 env hits
14. [https://iie.smu.edu.sg/node/13651](https://iie.smu.edu.sg/node/13651) — `en`, 248 tokens, 1 env hits — keywords: `sustainable`×1
15. [https://iie.smu.edu.sg/node/12471](https://iie.smu.edu.sg/node/12471) — `en`, 482 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `environment` × 8
- `sustainability` × 7
- `sustainable` × 6
- `waste` × 6
- `water` × 4
- `environments` × 3
- `climate` × 3
- `natural` × 2
- `air` × 2
- `eco-friendly` × 1
- `emissions` × 1
- `environmental` × 1
- `watershed` × 1
- `recycled` × 1
- `recycling` × 1
- `wastage` × 1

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
