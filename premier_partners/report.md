# Word Count Report: https://www.premierpartners.co.kr

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** ko
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 7,012
- **env_word_count:** 30
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `ko` → [https://premierpartners.co.kr/](https://premierpartners.co.kr/)

## Sources cited (pages crawled)

1. [https://premierpartners.co.kr/](https://premierpartners.co.kr/) — `ko`, 9 tokens, 0 env hits
2. [https://premierpartners.co.kr/kr/about-premier-partners](https://premierpartners.co.kr/kr/about-premier-partners) — `ko`, 141 tokens, 0 env hits
3. [https://premierpartners.co.kr/kr/esg](https://premierpartners.co.kr/kr/esg) — `ko`, 71 tokens, 0 env hits
4. [https://premierpartners.co.kr/en/about-premier-partners](https://premierpartners.co.kr/en/about-premier-partners) — `en`, 2,669 tokens, 9 env hits — keywords: `sustainable`×3, `environmental`×3, `environment`×1, `environmentally`×1, `preserve`×1
5. [https://premierpartners.co.kr/en/esg](https://premierpartners.co.kr/en/esg) — `en`, 484 tokens, 9 env hits — keywords: `environmental`×4, `environment`×3, `environmentally`×1, `sustainable`×1
6. [https://premierpartners.co.kr/kr/portfolio](https://premierpartners.co.kr/kr/portfolio) — `en`, 1,549 tokens, 6 env hits — keywords: `energy`×2, `environment-focused`×1, `watersports`×1, `air`×1, `recycling`×1
7. [https://premierpartners.co.kr/kr/team-2](https://premierpartners.co.kr/kr/team-2) — `ko`, 219 tokens, 0 env hits
8. [https://premierpartners.co.kr/kr/home](https://premierpartners.co.kr/kr/home) — `ko`, 9 tokens, 0 env hits
9. [https://premierpartners.co.kr/en/home](https://premierpartners.co.kr/en/home) — `en`, 143 tokens, 0 env hits
10. [https://premierpartners.co.kr/kr/history](https://premierpartners.co.kr/kr/history) — `ko`, 76 tokens, 0 env hits
11. [https://premierpartners.co.kr/kr/our-partners](https://premierpartners.co.kr/kr/our-partners) — `ko`, 24 tokens, 0 env hits
12. [https://premierpartners.co.kr/kr/stw-code](https://premierpartners.co.kr/kr/stw-code) — `ko`, 106 tokens, 0 env hits
13. [https://premierpartners.co.kr/eexx](https://premierpartners.co.kr/eexx) — `en`, 1,494 tokens, 6 env hits — keywords: `energy`×2, `environment-focused`×1, `watersports`×1, `air`×1, `recycling`×1
14. [https://premierpartners.co.kr/kr](https://premierpartners.co.kr/kr) — `en`, 9 tokens, 0 env hits
15. [https://premierpartners.co.kr/en](https://premierpartners.co.kr/en) — `en`, 9 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 7
- `sustainable` × 4
- `environment` × 4
- `energy` × 4
- `environmentally` × 2
- `environment-focused` × 2
- `watersports` × 2
- `air` × 2
- `recycling` × 2
- `preserve` × 1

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
