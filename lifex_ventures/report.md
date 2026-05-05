# Word Count Report: https://www.lifexglobal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,979
- **env_word_count:** 14
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://lifexglobal.com/](https://lifexglobal.com/)

## Sources cited (pages crawled)

1. [https://lifexglobal.com/](https://lifexglobal.com/) — `en`, 1,639 tokens, 1 env hits — keywords: `environment`×1
2. [https://lifexglobal.com/about-us](https://lifexglobal.com/about-us) — `en`, 2,397 tokens, 5 env hits — keywords: `environment`×2, `energy`×2, `sustainable`×1
3. [https://lifexglobal.com/accelerator](https://lifexglobal.com/accelerator) — `en`, 1,273 tokens, 0 env hits
4. [https://lifexglobal.com/catalyst](https://lifexglobal.com/catalyst) — `en`, 1,008 tokens, 0 env hits
5. [https://lifexglobal.com/initiatives](https://lifexglobal.com/initiatives) — `en`, 1,645 tokens, 0 env hits
6. [https://lifexglobal.com/launchpad](https://lifexglobal.com/launchpad) — `en`, 1,342 tokens, 1 env hits — keywords: `energy`×1
7. [https://lifexglobal.com/news](https://lifexglobal.com/news) — `en`, 389 tokens, 0 env hits
8. [https://lifexglobal.com/ventures](https://lifexglobal.com/ventures) — `en`, 2,554 tokens, 3 env hits — keywords: `energy`×1, `environments`×1, `air`×1
9. [https://lifexglobal.com/lifex-company-spotlight-netramind-innovations](https://lifexglobal.com/lifex-company-spotlight-netramind-innovations) — `en`, 860 tokens, 2 env hits — keywords: `environments`×1, `energy`×1
10. [https://lifexglobal.com/opening-the-front-door-to-life-science-innovation-in-western-pennsylvania](https://lifexglobal.com/opening-the-front-door-to-life-science-innovation-in-western-pennsylvania) — `en`, 616 tokens, 1 env hits — keywords: `environment`×1
11. [https://lifexglobal.com/lifex-ventures-portfolio-spotlight-aneurisk-inc](https://lifexglobal.com/lifex-ventures-portfolio-spotlight-aneurisk-inc) — `en`, 451 tokens, 0 env hits
12. [https://lifexglobal.com/arvind-venkat-md-joins-lifex-roundtable](https://lifexglobal.com/arvind-venkat-md-joins-lifex-roundtable) — `en`, 752 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://lifexglobal.com/events](https://lifexglobal.com/events) — `en`, 7 tokens, 0 env hits
14. [https://lifexglobal.com/thank-you](https://lifexglobal.com/thank-you) — `en`, 22 tokens, 0 env hits
15. [https://lifexglobal.com/news-resources/lifex-white-paper-early-stage-life-science-innovation](https://lifexglobal.com/news-resources/lifex-white-paper-early-stage-life-science-innovation) — `en`, 24 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `environment` × 4
- `sustainable` × 2
- `environments` × 2
- `air` × 1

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
