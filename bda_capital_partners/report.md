# Word Count Report: https://bdacapitalprod.wpenginepowered.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,743
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://bdacapitalprod.wpenginepowered.com/](https://bdacapitalprod.wpenginepowered.com/)

## Sources cited (pages crawled)

1. [https://bdacapitalprod.wpenginepowered.com/](https://bdacapitalprod.wpenginepowered.com/) — `en`, 243 tokens, 0 env hits
2. [https://bdacapitalprod.wpenginepowered.com/about-us](https://bdacapitalprod.wpenginepowered.com/about-us) — `en`, 16 tokens, 0 env hits
3. [https://bdacapitalprod.wpenginepowered.com/sectors/services](https://bdacapitalprod.wpenginepowered.com/sectors/services) — `en`, 103 tokens, 2 env hits — keywords: `recycling`×1, `waste`×1
4. [https://bdacapitalprod.wpenginepowered.com/sectors/technology](https://bdacapitalprod.wpenginepowered.com/sectors/technology) — `en`, 115 tokens, 0 env hits
5. [https://bdacapitalprod.wpenginepowered.com/services](https://bdacapitalprod.wpenginepowered.com/services) — `en`, 296 tokens, 0 env hits
6. [https://bdacapitalprod.wpenginepowered.com/team](https://bdacapitalprod.wpenginepowered.com/team) — `en`, 259 tokens, 0 env hits
7. [https://bdacapitalprod.wpenginepowered.com/sectors/chemicals](https://bdacapitalprod.wpenginepowered.com/sectors/chemicals) — `en`, 85 tokens, 0 env hits
8. [https://bdacapitalprod.wpenginepowered.com/sectors/industrials](https://bdacapitalprod.wpenginepowered.com/sectors/industrials) — `en`, 96 tokens, 0 env hits
9. [https://bdacapitalprod.wpenginepowered.com/news](https://bdacapitalprod.wpenginepowered.com/news) — `en`, 149 tokens, 0 env hits
10. [https://bdacapitalprod.wpenginepowered.com/bdanews/covid-19-impact-on-opportunities-in-the-china-health-sector](https://bdacapitalprod.wpenginepowered.com/bdanews/covid-19-impact-on-opportunities-in-the-china-health-sector) — `en`, 443 tokens, 0 env hits
11. [https://bdacapitalprod.wpenginepowered.com/bdanews/coronavirus-how-the-epidemic-is-impacting-the-asian-consumer-sector-and-ma-market](https://bdacapitalprod.wpenginepowered.com/bdanews/coronavirus-how-the-epidemic-is-impacting-the-asian-consumer-sector-and-ma-market) — `en`, 566 tokens, 0 env hits
12. [https://bdacapitalprod.wpenginepowered.com/sectors/health](https://bdacapitalprod.wpenginepowered.com/sectors/health) — `en`, 154 tokens, 0 env hits
13. [https://bdacapitalprod.wpenginepowered.com/page-not-found](https://bdacapitalprod.wpenginepowered.com/page-not-found) — `en`, 16 tokens, 0 env hits
14. [https://bdacapitalprod.wpenginepowered.com/sectors](https://bdacapitalprod.wpenginepowered.com/sectors) — `en`, 102 tokens, 0 env hits
15. [https://bdacapitalprod.wpenginepowered.com/sectors/consumer-retail](https://bdacapitalprod.wpenginepowered.com/sectors/consumer-retail) — `en`, 100 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `recycling` × 1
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
