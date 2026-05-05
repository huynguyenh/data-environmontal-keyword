# Word Count Report: https://www.zentro.se

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,739
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://zentro.se/](https://zentro.se/)

## Sources cited (pages crawled)

1. [https://zentro.se/](https://zentro.se/) — `en`, 677 tokens, 0 env hits
2. [https://zentro.se/lendela-com-raises-s1-3-million-to-help-save-on-personal-loans](https://zentro.se/lendela-com-raises-s1-3-million-to-help-save-on-personal-loans) — `en`, 617 tokens, 0 env hits
3. [https://zentro.se/pensionera](https://zentro.se/pensionera) — `en`, 177 tokens, 0 env hits
4. [https://zentro.se/finanzero-raises-usd-3-6-million-in-series-a-funding-round](https://zentro.se/finanzero-raises-usd-3-6-million-in-series-a-funding-round) — `en`, 301 tokens, 0 env hits
5. [https://zentro.se/zentro-founders-launches-in-brazil](https://zentro.se/zentro-founders-launches-in-brazil) — `en`, 488 tokens, 0 env hits
6. [https://zentro.se/finanzero-raises-usd-11-million-in-series-b-round](https://zentro.se/finanzero-raises-usd-11-million-in-series-b-round) — `en`, 425 tokens, 0 env hits
7. [https://zentro.se/services](https://zentro.se/services) — `en`, 73 tokens, 0 env hits
8. [https://zentro.se/services/consultants-2](https://zentro.se/services/consultants-2) — `en`, 11 tokens, 0 env hits
9. [https://zentro.se/lendela-com-raises-s1-3-million-to-help-save-on-personal-loans/lendela-mobile](https://zentro.se/lendela-com-raises-s1-3-million-to-help-save-on-personal-loans/lendela-mobile) — `mixed`, 8 tokens, 0 env hits
10. [https://zentro.se/finanzero](https://zentro.se/finanzero) — `en`, 489 tokens, 0 env hits
11. [https://zentro.se/portfolio](https://zentro.se/portfolio) — `en`, 288 tokens, 0 env hits
12. [https://zentro.se/team](https://zentro.se/team) — `en`, 66 tokens, 0 env hits
13. [https://zentro.se/zentro](https://zentro.se/zentro) — `en`, 94 tokens, 0 env hits
14. [https://zentro.se/311-2/hela-teamet-kopia-fixed](https://zentro.se/311-2/hela-teamet-kopia-fixed) — `en`, 13 tokens, 0 env hits
15. [https://zentro.se/finanzero-raises-usd-3-6-million-in-series-a-funding-round/pressbild-finanzero](https://zentro.se/finanzero-raises-usd-3-6-million-in-series-a-funding-round/pressbild-finanzero) — `de`, 12 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
