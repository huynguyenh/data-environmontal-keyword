# Word Count Report: https://meltwater.org

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,071
- **env_word_count:** 8
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://meltwater.org/](https://meltwater.org/)

## Sources cited (pages crawled)

1. [https://meltwater.org/](https://meltwater.org/) — `en`, 599 tokens, 0 env hits
2. [https://meltwater.org/2022/06/24/ipccs-sixth-assessment-report-a-media-impact-analysis](https://meltwater.org/2022/06/24/ipccs-sixth-assessment-report-a-media-impact-analysis) — `en`, 146 tokens, 3 env hits — keywords: `climate`×3
3. [https://meltwater.org/2022/09/16/mest-africa-programs-impact-report](https://meltwater.org/2022/09/16/mest-africa-programs-impact-report) — `en`, 294 tokens, 0 env hits
4. [https://meltwater.org/2025/07/24/mest-scale-impact-report](https://meltwater.org/2025/07/24/mest-scale-impact-report) — `en`, 375 tokens, 0 env hits
5. [https://meltwater.org/alumni-achievement/henry-mascots-curacel-named-among-worlds-100-most-promising-impact-startups](https://meltwater.org/alumni-achievement/henry-mascots-curacel-named-among-worlds-100-most-promising-impact-startups) — `en`, 127 tokens, 0 env hits
6. [https://meltwater.org/2025/08/04/the-meltwater-entrepreneurial-school-of-technology-mest-africa-launches-the-mest-africa-challenge-2025-in-partnership-with-absa](https://meltwater.org/2025/08/04/the-meltwater-entrepreneurial-school-of-technology-mest-africa-launches-the-mest-africa-challenge-2025-in-partnership-with-absa) — `en`, 899 tokens, 0 env hits
7. [https://meltwater.org/2025/11/05/the-meltwater-entrepreneurial-school-of-technology-and-absa-announce-top-10-finalists-for-the-mest-africa-challenge-2025](https://meltwater.org/2025/11/05/the-meltwater-entrepreneurial-school-of-technology-and-absa-announce-top-10-finalists-for-the-mest-africa-challenge-2025) — `en`, 560 tokens, 0 env hits
8. [https://meltwater.org/mest-updates](https://meltwater.org/mest-updates) — `en`, 904 tokens, 0 env hits
9. [https://meltwater.org/2025/10/23/mest-africa-and-absa-announce-20-semi-finalists-for-the-mest-africa-challenge-2025](https://meltwater.org/2025/10/23/mest-africa-and-absa-announce-20-semi-finalists-for-the-mest-africa-challenge-2025) — `en`, 888 tokens, 2 env hits — keywords: `waste-to-value`×1, `recycling`×1
10. [https://meltwater.org/team](https://meltwater.org/team) — `en`, 310 tokens, 0 env hits
11. [https://meltwater.org/our-entrepreneurs](https://meltwater.org/our-entrepreneurs) — `en`, 1,237 tokens, 0 env hits
12. [https://meltwater.org/resources](https://meltwater.org/resources) — `en`, 1,748 tokens, 0 env hits
13. [https://meltwater.org/mest-ai-startup-program](https://meltwater.org/mest-ai-startup-program) — `en`, 1,963 tokens, 3 env hits — keywords: `sustainability`×1, `sustainable`×1, `environment`×1
14. [https://meltwater.org/reports-and-resources](https://meltwater.org/reports-and-resources) — `?`, 0 tokens, 0 env hits
15. [https://meltwater.org/newsletters](https://meltwater.org/newsletters) — `en`, 21 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 3
- `waste-to-value` × 1
- `recycling` × 1
- `sustainability` × 1
- `sustainable` × 1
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
