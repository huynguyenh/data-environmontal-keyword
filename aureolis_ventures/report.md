# Word Count Report: https://www.aureolis.co.in

## Summary

- **crawl_status:** success
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,325
- **env_word_count:** 50
- **env_orientation_raw:** 2.15%

## Multi-language alternates declared by site

- `en` → [https://aureolis.co.in/](https://aureolis.co.in/)

## Sources cited (pages crawled)

1. [https://aureolis.co.in/](https://aureolis.co.in/) — `en`, 115 tokens, 2 env hits — keywords: `climate`×2
2. [https://aureolis.co.in/about](https://aureolis.co.in/about) — `en`, 149 tokens, 0 env hits
3. [https://aureolis.co.in/portfolio](https://aureolis.co.in/portfolio) — `en`, 688 tokens, 14 env hits — keywords: `carbon`×4, `climate`×2, `wastewater`×2, `water`×2, `sustainable`×1, `environment`×1, `waste`×1, `air`×1
4. [https://aureolis.co.in/investment-philosophy](https://aureolis.co.in/investment-philosophy) — `en`, 290 tokens, 4 env hits — keywords: `climate`×2, `carbon`×1, `energy`×1
5. [https://aureolis.co.in/insights](https://aureolis.co.in/insights) — `en`, 726 tokens, 28 env hits — keywords: `water`×11, `climate`×7, `sustainable`×6, `sustainability`×4
6. [https://aureolis.co.in/team/jo-pattabiraman](https://aureolis.co.in/team/jo-pattabiraman) — `en`, 28 tokens, 0 env hits
7. [https://aureolis.co.in/team/ruchi-jain-hanasoge](https://aureolis.co.in/team/ruchi-jain-hanasoge) — `en`, 29 tokens, 0 env hits
8. [https://aureolis.co.in/team/arnav-gulati](https://aureolis.co.in/team/arnav-gulati) — `en`, 64 tokens, 0 env hits
9. [https://aureolis.co.in/team/paula-mariwala](https://aureolis.co.in/team/paula-mariwala) — `en`, 148 tokens, 2 env hits — keywords: `sustainability`×2
10. [https://aureolis.co.in/team/tvisha-mehta](https://aureolis.co.in/team/tvisha-mehta) — `en`, 88 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 13
- `water` × 13
- `sustainable` × 7
- `sustainability` × 6
- `carbon` × 5
- `wastewater` × 2
- `environment` × 1
- `waste` × 1
- `air` × 1
- `energy` × 1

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
