# Word Count Report: https://www.taurus.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,781
- **env_word_count:** 2
- **env_orientation_raw:** 0.07%

## Multi-language alternates declared by site

- `en` → [https://taurus.vc/](https://taurus.vc/)

## Sources cited (pages crawled)

1. [https://taurus.vc/](https://taurus.vc/) — `en`, 16 tokens, 0 env hits
2. [https://taurus.vc/about](https://taurus.vc/about) — `en`, 30 tokens, 0 env hits
3. [https://taurus.vc/portfolio](https://taurus.vc/portfolio) — `en`, 1,156 tokens, 2 env hits — keywords: `waste`×1, `sustainable`×1
4. [https://taurus.vc/investors](https://taurus.vc/investors) — `en`, 68 tokens, 0 env hits
5. [https://taurus.vc/social-media-logos](https://taurus.vc/social-media-logos) — `en`, 23 tokens, 0 env hits
6. [https://taurus.vc/portfolio3](https://taurus.vc/portfolio3) — `en`, 13 tokens, 0 env hits
7. [https://taurus.vc/home2](https://taurus.vc/home2) — `en`, 11 tokens, 0 env hits
8. [https://taurus.vc/home](https://taurus.vc/home) — `en`, 16 tokens, 0 env hits
9. [https://taurus.vc/tour](https://taurus.vc/tour) — `en`, 18 tokens, 0 env hits
10. [https://taurus.vc/insights](https://taurus.vc/insights) — `en`, 18 tokens, 0 env hits
11. [https://taurus.vc/gallery](https://taurus.vc/gallery) — `en`, 11 tokens, 0 env hits
12. [https://taurus.vc/portfoliocos](https://taurus.vc/portfoliocos) — `en`, 11 tokens, 0 env hits
13. [https://taurus.vc/press](https://taurus.vc/press) — `en`, 110 tokens, 0 env hits
14. [https://taurus.vc/news](https://taurus.vc/news) — `en`, 90 tokens, 0 env hits
15. [https://taurus.vc/read-me-encore](https://taurus.vc/read-me-encore) — `en`, 1,190 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `waste` × 1
- `sustainable` × 1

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
