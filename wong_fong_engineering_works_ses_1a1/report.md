# Word Count Report: https://wongfong.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,085
- **env_word_count:** 37
- **env_orientation_raw:** 0.25%

## Multi-language alternates declared by site

- `en` → [https://wongfong.com/](https://wongfong.com/)

## Sources cited (pages crawled)

1. [https://wongfong.com/](https://wongfong.com/) — `en`, 1,185 tokens, 2 env hits — keywords: `waste`×2
2. [https://wongfong.com/about-us/history](https://wongfong.com/about-us/history) — `en`, 2,096 tokens, 4 env hits — keywords: `waste`×4
3. [https://wongfong.com/about-us](https://wongfong.com/about-us) — `en`, 1,105 tokens, 2 env hits — keywords: `waste`×2
4. [https://wongfong.com/news-events/from-classroom-to-real-world-impact-ntu-interns-at-wong-fong](https://wongfong.com/news-events/from-classroom-to-real-world-impact-ntu-interns-at-wong-fong) — `en`, 959 tokens, 1 env hits — keywords: `sustainable`×1
5. [https://wongfong.com/highlights/shared-values-and-success-reflecting-on-10-years-with-pottinger](https://wongfong.com/highlights/shared-values-and-success-reflecting-on-10-years-with-pottinger) — `en`, 927 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1
6. [https://wongfong.com/news-events/successful-commissioning-of-the-multitel-mt240-marks-regional-progress](https://wongfong.com/news-events/successful-commissioning-of-the-multitel-mt240-marks-regional-progress) — `en`, 912 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://wongfong.com/news-events/uniting-leaders-for-strategic-alignment-and-sustainable-growth](https://wongfong.com/news-events/uniting-leaders-for-strategic-alignment-and-sustainable-growth) — `en`, 973 tokens, 4 env hits — keywords: `sustainable`×4
8. [https://wongfong.com/products/urban-material-regeneration-solutions](https://wongfong.com/products/urban-material-regeneration-solutions) — `en`, 1,112 tokens, 16 env hits — keywords: `waste`×13, `recyclable`×1, `sustainable`×1, `environment`×1
9. [https://wongfong.com/products](https://wongfong.com/products) — `?`, 0 tokens, 0 env hits
10. [https://wongfong.com/products/specialised-commercial-vehicles](https://wongfong.com/products/specialised-commercial-vehicles) — `en`, 942 tokens, 0 env hits
11. [https://wongfong.com/products/e-mobility-alke-electric-vehicles](https://wongfong.com/products/e-mobility-alke-electric-vehicles) — `en`, 724 tokens, 0 env hits
12. [https://wongfong.com/services/used-lorry-crane](https://wongfong.com/services/used-lorry-crane) — `en`, 924 tokens, 0 env hits
13. [https://wongfong.com/products/em](https://wongfong.com/products/em) — `en`, 724 tokens, 0 env hits
14. [https://wongfong.com/products/lorry-crane](https://wongfong.com/products/lorry-crane) — `en`, 1,636 tokens, 3 env hits — keywords: `landscaping`×2, `waste`×1
15. [https://wongfong.com/products/military-homeland-security](https://wongfong.com/products/military-homeland-security) — `en`, 866 tokens, 2 env hits — keywords: `air`×1, `environmental`×1

## Env-word breakdown (matched, in original language)

- `waste` × 23
- `sustainable` × 8
- `landscaping` × 2
- `recyclable` × 1
- `environment` × 1
- `air` × 1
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
