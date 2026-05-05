# Word Count Report: https://www.felicis.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,254
- **env_word_count:** 29
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://felicis.com/](https://felicis.com/)

## Sources cited (pages crawled)

1. [https://felicis.com/](https://felicis.com/) — `en`, 957 tokens, 6 env hits — keywords: `energy`×4, `sustainable`×2
2. [https://felicis.com/about](https://felicis.com/about) — `en`, 2,112 tokens, 1 env hits — keywords: `energy`×1
3. [https://felicis.com/blog](https://felicis.com/blog) — `en`, 688 tokens, 0 env hits
4. [https://felicis.com/team](https://felicis.com/team) — `en`, 28 tokens, 0 env hits
5. [https://felicis.com/fellows](https://felicis.com/fellows) — `en`, 819 tokens, 0 env hits
6. [https://felicis.com/focus-areas/artificial-intelligence](https://felicis.com/focus-areas/artificial-intelligence) — `en`, 1,412 tokens, 0 env hits
7. [https://felicis.com/portfolio](https://felicis.com/portfolio) — `en`, 3,265 tokens, 2 env hits — keywords: `climate`×2
8. [https://felicis.com/focus-areas/resilience-and-energy](https://felicis.com/focus-areas/resilience-and-energy) — `en`, 446 tokens, 12 env hits — keywords: `energy`×12
9. [https://felicis.com/focus-areas/security-and-defense](https://felicis.com/focus-areas/security-and-defense) — `en`, 791 tokens, 0 env hits
10. [https://felicis.com/focus-areas/health-and-bio](https://felicis.com/focus-areas/health-and-bio) — `en`, 676 tokens, 0 env hits
11. [https://felicis.com/companies/Disco Technology](https://felicis.com/companies/Disco Technology) — `en`, 3,265 tokens, 2 env hits — keywords: `climate`×2
12. [https://felicis.com/companies/Producteev](https://felicis.com/companies/Producteev) — `en`, 3,265 tokens, 2 env hits — keywords: `climate`×2
13. [https://felicis.com/focus-areas](https://felicis.com/focus-areas) — `?`, 0 tokens, 0 env hits
14. [https://felicis.com/companies/Aardvark](https://felicis.com/companies/Aardvark) — `en`, 3,265 tokens, 2 env hits — keywords: `climate`×2
15. [https://felicis.com/companies/Aaru](https://felicis.com/companies/Aaru) — `en`, 3,265 tokens, 2 env hits — keywords: `climate`×2

## Env-word breakdown (matched, in original language)

- `energy` × 17
- `climate` × 10
- `sustainable` × 2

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
