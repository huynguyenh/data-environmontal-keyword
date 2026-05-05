# Word Count Report: https://www.8vc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 13,710
- **env_word_count:** 10
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://8vc.com/](https://8vc.com/)

## Sources cited (pages crawled)

1. [https://8vc.com/](https://8vc.com/) — `en`, 364 tokens, 0 env hits
2. [https://8vc.com/about-us](https://8vc.com/about-us) — `en`, 420 tokens, 0 env hits
3. [https://8vc.com/about-us-split-01](https://8vc.com/about-us-split-01) — `en`, 503 tokens, 0 env hits
4. [https://8vc.com/resources/8vc-our-values](https://8vc.com/resources/8vc-our-values) — `en`, 3,906 tokens, 8 env hits — keywords: `energy`×4, `waste`×4
5. [https://8vc.com/resources/how-200mph-flying-cars-are-about-to-change-the-world](https://8vc.com/resources/how-200mph-flying-cars-are-about-to-change-the-world) — `en`, 444 tokens, 0 env hits
6. [https://8vc.com/resources/how-covid-19-is-impacting-the-freight-industry-and-what-we-can-do-to-move-supplies-faster](https://8vc.com/resources/how-covid-19-is-impacting-the-freight-industry-and-what-we-can-do-to-move-supplies-faster) — `en`, 1,081 tokens, 0 env hits
7. [https://8vc.com/resources/on-the-founding-and-mission-of-opengov](https://8vc.com/resources/on-the-founding-and-mission-of-opengov) — `en`, 1,072 tokens, 0 env hits
8. [https://8vc.com/resources/opengov-a-changing-guard-a-continuing-mission](https://8vc.com/resources/opengov-a-changing-guard-a-continuing-mission) — `en`, 2,908 tokens, 1 env hits — keywords: `waste`×1
9. [https://8vc.com/resources/our-mission](https://8vc.com/resources/our-mission) — `en`, 483 tokens, 0 env hits
10. [https://8vc.com/resources/quantifying-the-impact-of-genai-developer-tools](https://8vc.com/resources/quantifying-the-impact-of-genai-developer-tools) — `en`, 1,114 tokens, 1 env hits — keywords: `environments`×1
11. [https://8vc.com/resources/stephen-harper-rejecting-wokeness-addressing-china-and-defending-western-values](https://8vc.com/resources/stephen-harper-rejecting-wokeness-addressing-china-and-defending-western-values) — `en`, 443 tokens, 0 env hits
12. [https://8vc.com/resources/how-ai-agents-are-creating-12x-productivity-gains](https://8vc.com/resources/how-ai-agents-are-creating-12x-productivity-gains) — `en`, 444 tokens, 0 env hits
13. [https://8vc.com/companies/saronic](https://8vc.com/companies/saronic) — `en`, 187 tokens, 0 env hits
14. [https://8vc.com/companies/casetext](https://8vc.com/companies/casetext) — `en`, 161 tokens, 0 env hits
15. [https://8vc.com/companies/hopscotch](https://8vc.com/companies/hopscotch) — `en`, 180 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 5
- `energy` × 4
- `environments` × 1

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
