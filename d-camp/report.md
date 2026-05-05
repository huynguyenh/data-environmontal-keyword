# Word Count Report: https://dcamp.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** mixed
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 7,977
- **env_word_count:** 4
- **env_orientation_raw:** 0.05%

## Multi-language alternates declared by site

- `ko` → [https://dcamp.kr/](https://dcamp.kr/)

## Sources cited (pages crawled)

1. [https://dcamp.kr/](https://dcamp.kr/) — `vi`, 485 tokens, 0 env hits
2. [https://dcamp.kr/about/what-we-do](https://dcamp.kr/about/what-we-do) — `en`, 31 tokens, 0 env hits
3. [https://dcamp.kr/about/who-we-are](https://dcamp.kr/about/who-we-are) — `mixed`, 374 tokens, 0 env hits
4. [https://dcamp.kr/program/family-service](https://dcamp.kr/program/family-service) — `mixed`, 660 tokens, 0 env hits
5. [https://dcamp.kr/program/officehour?tab=1](https://dcamp.kr/program/officehour?tab=1) — `vi`, 252 tokens, 0 env hits
6. [https://dcamp.kr/program/global](https://dcamp.kr/program/global) — `sq`, 62 tokens, 0 env hits
7. [https://dcamp.kr/en](https://dcamp.kr/en) — `en`, 1,123 tokens, 4 env hits — keywords: `environment`×2, `sustainable`×1, `environments`×1
8. [https://dcamp.kr/program/investment](https://dcamp.kr/program/investment) — `vi`, 1,575 tokens, 0 env hits
9. [https://dcamp.kr/program/space](https://dcamp.kr/program/space) — `vi`, 934 tokens, 0 env hits
10. [https://dcamp.kr/program/batch](https://dcamp.kr/program/batch) — `sq`, 357 tokens, 0 env hits
11. [https://dcamp.kr/program/dday](https://dcamp.kr/program/dday) — `sq`, 562 tokens, 0 env hits
12. [https://dcamp.kr/program/officehour](https://dcamp.kr/program/officehour) — `vi`, 252 tokens, 0 env hits
13. [https://dcamp.kr/program/220841](https://dcamp.kr/program/220841) — `sq`, 162 tokens, 0 env hits
14. [https://dcamp.kr/jp](https://dcamp.kr/jp) — `pt`, 1,086 tokens, 0 env hits
15. [https://dcamp.kr/startups](https://dcamp.kr/startups) — `en`, 62 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `sustainable` × 1
- `environments` × 1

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
