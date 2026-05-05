# Word Count Report: https://www.kejorahq.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,398
- **env_word_count:** 19
- **env_orientation_raw:** 0.56%

## Multi-language alternates declared by site

- `en` → [https://kejorahq.com/](https://kejorahq.com/)

## Sources cited (pages crawled)

1. [https://kejorahq.com/](https://kejorahq.com/) — `en`, 439 tokens, 5 env hits — keywords: `energy`×4, `sustainability`×1
2. [https://kejorahq.com/about/company-kejora](https://kejorahq.com/about/company-kejora) — `en`, 328 tokens, 1 env hits — keywords: `sustainability`×1
3. [https://kejorahq.com/sector/sustainability-%26-renewable-energy](https://kejorahq.com/sector/sustainability-%26-renewable-energy) — `en`, 298 tokens, 7 env hits — keywords: `energy`×3, `sustainability`×2, `sustainable`×1, `environmental`×1
4. [https://kejorahq.com/insights-1/kejora-with-dancham-talks-about-indonesian-digital-industry](https://kejorahq.com/insights-1/kejora-with-dancham-talks-about-indonesian-digital-industry) — `en`, 116 tokens, 0 env hits
5. [https://kejorahq.com/insights-1/5-realistic-reasons-to-be-a-sustainable-company](https://kejorahq.com/insights-1/5-realistic-reasons-to-be-a-sustainable-company) — `en`, 116 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://kejorahq.com/about/company](https://kejorahq.com/about/company) — `en`, 470 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://kejorahq.com/insight](https://kejorahq.com/insight) — `en`, 222 tokens, 2 env hits — keywords: `energy`×2
8. [https://kejorahq.com/sectors](https://kejorahq.com/sectors) — `en`, 162 tokens, 2 env hits — keywords: `sustainability`×1, `energy`×1
9. [https://kejorahq.com/portfolios/kedaipangan](https://kejorahq.com/portfolios/kedaipangan) — `en`, 161 tokens, 0 env hits
10. [https://kejorahq.com/portfolios/aerodyne](https://kejorahq.com/portfolios/aerodyne) — `en`, 294 tokens, 0 env hits
11. [https://kejorahq.com/portfolios/ohora](https://kejorahq.com/portfolios/ohora) — `en`, 183 tokens, 0 env hits
12. [https://kejorahq.com/portfolio](https://kejorahq.com/portfolio) — `en`, 47 tokens, 0 env hits
13. [https://kejorahq.com/portfolios/pinkfong](https://kejorahq.com/portfolios/pinkfong) — `en`, 211 tokens, 0 env hits
14. [https://kejorahq.com/portfolios/kredivo](https://kejorahq.com/portfolios/kredivo) — `en`, 182 tokens, 0 env hits
15. [https://kejorahq.com/portfolios/sicepat-ekspres](https://kejorahq.com/portfolios/sicepat-ekspres) — `en`, 169 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 10
- `sustainability` × 6
- `sustainable` × 2
- `environmental` × 1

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
