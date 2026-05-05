# Word Count Report: https://www.faralloncapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,092
- **env_word_count:** 1
- **env_orientation_raw:** 0.01%

## Multi-language alternates declared by site

- `en` → [https://faralloncapital.com/](https://faralloncapital.com/)

## Sources cited (pages crawled)

1. [https://faralloncapital.com/](https://faralloncapital.com/) — `en`, 116 tokens, 0 env hits
2. [https://faralloncapital.com/about-us---2025-1](https://faralloncapital.com/about-us---2025-1) — `en`, 509 tokens, 0 env hits
3. [https://faralloncapital.com/user-agreement](https://faralloncapital.com/user-agreement) — `en`, 1,941 tokens, 0 env hits
4. [https://faralloncapital.com/our-people/nicolas-giauque](https://faralloncapital.com/our-people/nicolas-giauque) — `en`, 146 tokens, 0 env hits
5. [https://faralloncapital.com/imposter-warning](https://faralloncapital.com/imposter-warning) — `en`, 560 tokens, 1 env hits — keywords: `environment`×1
6. [https://faralloncapital.com/core-strategies](https://faralloncapital.com/core-strategies) — `en`, 513 tokens, 0 env hits
7. [https://faralloncapital.com/gdpr-notice](https://faralloncapital.com/gdpr-notice) — `en`, 1,548 tokens, 0 env hits
8. [https://faralloncapital.com/our-people](https://faralloncapital.com/our-people) — `en`, 639 tokens, 0 env hits
9. [https://faralloncapital.com/our-people/andrew-spokes](https://faralloncapital.com/our-people/andrew-spokes) — `en`, 169 tokens, 0 env hits
10. [https://faralloncapital.com/our-people/jawad-ahmed](https://faralloncapital.com/our-people/jawad-ahmed) — `en`, 148 tokens, 0 env hits
11. [https://faralloncapital.com/our-people/oise-akhigbe](https://faralloncapital.com/our-people/oise-akhigbe) — `en`, 144 tokens, 0 env hits
12. [https://faralloncapital.com/our-people/ahaan-arora](https://faralloncapital.com/our-people/ahaan-arora) — `en`, 157 tokens, 0 env hits
13. [https://faralloncapital.com/our-people/steven-m-augarten](https://faralloncapital.com/our-people/steven-m-augarten) — `en`, 133 tokens, 0 env hits
14. [https://faralloncapital.com/our-people/vikram-bagaria](https://faralloncapital.com/our-people/vikram-bagaria) — `en`, 226 tokens, 0 env hits
15. [https://faralloncapital.com/our-people/eduardo-ballesteros](https://faralloncapital.com/our-people/eduardo-ballesteros) — `en`, 143 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 1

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
