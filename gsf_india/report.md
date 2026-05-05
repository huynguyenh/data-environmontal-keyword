# Word Count Report: https://www.gsfindia.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,936
- **env_word_count:** 10
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://gsfindia.com/](https://gsfindia.com/)

## Sources cited (pages crawled)

1. [https://gsfindia.com/](https://gsfindia.com/) — `en`, 107 tokens, 0 env hits
2. [https://gsfindia.com/our-thesis](https://gsfindia.com/our-thesis) — `en`, 364 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
3. [https://gsfindia.com/good-soul-fella-capital](https://gsfindia.com/good-soul-fella-capital) — `en`, 926 tokens, 0 env hits
4. [https://gsfindia.com/super-angels-academy](https://gsfindia.com/super-angels-academy) — `en`, 1,027 tokens, 1 env hits — keywords: `environment`×1
5. [https://gsfindia.com/our-team](https://gsfindia.com/our-team) — `en`, 564 tokens, 0 env hits
6. [https://gsfindia.com/events](https://gsfindia.com/events) — `en`, 476 tokens, 2 env hits — keywords: `climate`×2
7. [https://gsfindia.com/portfolio](https://gsfindia.com/portfolio) — `en`, 78 tokens, 0 env hits
8. [https://gsfindia.com/get-funding](https://gsfindia.com/get-funding) — `en`, 504 tokens, 0 env hits
9. [https://gsfindia.com/founders-academy](https://gsfindia.com/founders-academy) — `en`, 1,238 tokens, 1 env hits — keywords: `environment`×1
10. [https://gsfindia.com/good-soul-fella-capital?e02be373_page=2](https://gsfindia.com/good-soul-fella-capital?e02be373_page=2) — `en`, 924 tokens, 0 env hits
11. [https://gsfindia.com/super-angels-academy?72386e9d_page=2](https://gsfindia.com/super-angels-academy?72386e9d_page=2) — `en`, 1,026 tokens, 1 env hits — keywords: `environment`×1
12. [https://gsfindia.com/events/gsf-founders--investors-retreat-goa-2025](https://gsfindia.com/events/gsf-founders--investors-retreat-goa-2025) — `en`, 227 tokens, 0 env hits
13. [https://gsfindia.com/events/bangalore-conference](https://gsfindia.com/events/bangalore-conference) — `en`, 213 tokens, 1 env hits — keywords: `climate`×1
14. [https://gsfindia.com/events/gsf-spring-mixer-2025](https://gsfindia.com/events/gsf-spring-mixer-2025) — `en`, 120 tokens, 0 env hits
15. [https://gsfindia.com/events/gsf-venture-brunches-2024](https://gsfindia.com/events/gsf-venture-brunches-2024) — `en`, 142 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `climate` × 4
- `environment` × 3
- `sustainable` × 2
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
