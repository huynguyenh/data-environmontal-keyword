# Word Count Report: https://www.mettlesaltwealth.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,061
- **env_word_count:** 12
- **env_orientation_raw:** 0.24%

## Multi-language alternates declared by site

- `en` → [https://mettlesaltwealth.com/](https://mettlesaltwealth.com/)

## Sources cited (pages crawled)

1. [https://mettlesaltwealth.com/](https://mettlesaltwealth.com/) — `en`, 272 tokens, 0 env hits
2. [https://mettlesaltwealth.com/about](https://mettlesaltwealth.com/about) — `en`, 516 tokens, 2 env hits — keywords: `sustainability`×2
3. [https://mettlesaltwealth.com/ricky-ow](https://mettlesaltwealth.com/ricky-ow) — `en`, 435 tokens, 2 env hits — keywords: `sustainable`×1, `air`×1
4. [https://mettlesaltwealth.com/team](https://mettlesaltwealth.com/team) — `en`, 210 tokens, 1 env hits — keywords: `environment`×1
5. [https://mettlesaltwealth.com/leanne-robers](https://mettlesaltwealth.com/leanne-robers) — `en`, 408 tokens, 0 env hits
6. [https://mettlesaltwealth.com/portfolio](https://mettlesaltwealth.com/portfolio) — `en`, 1,027 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
7. [https://mettlesaltwealth.com/alvin-poh](https://mettlesaltwealth.com/alvin-poh) — `en`, 255 tokens, 2 env hits — keywords: `wasting`×1, `air`×1
8. [https://mettlesaltwealth.com/nicholas-khoo](https://mettlesaltwealth.com/nicholas-khoo) — `en`, 340 tokens, 0 env hits
9. [https://mettlesaltwealth.com/jeffrey-seah](https://mettlesaltwealth.com/jeffrey-seah) — `en`, 302 tokens, 0 env hits
10. [https://mettlesaltwealth.com/news](https://mettlesaltwealth.com/news) — `en`, 285 tokens, 0 env hits
11. [https://mettlesaltwealth.com/kevin-tan](https://mettlesaltwealth.com/kevin-tan) — `en`, 275 tokens, 0 env hits
12. [https://mettlesaltwealth.com/docs-1](https://mettlesaltwealth.com/docs-1) — `en`, 132 tokens, 1 env hits — keywords: `environment`×1
13. [https://mettlesaltwealth.com/weixuanang](https://mettlesaltwealth.com/weixuanang) — `en`, 168 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://mettlesaltwealth.com/seok-hian-tang](https://mettlesaltwealth.com/seok-hian-tang) — `en`, 196 tokens, 0 env hits
15. [https://mettlesaltwealth.com/yanisa-suratpipit](https://mettlesaltwealth.com/yanisa-suratpipit) — `en`, 240 tokens, 1 env hits — keywords: `waste`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `sustainable` × 3
- `air` × 2
- `environment` × 2
- `wasting` × 1
- `waste` × 1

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
