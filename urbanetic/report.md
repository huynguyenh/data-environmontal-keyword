# Word Count Report: https://www.urbanetic.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,590
- **env_word_count:** 95
- **env_orientation_raw:** 1.70%

## Multi-language alternates declared by site

- `en` → [https://urbanetic.io/](https://urbanetic.io/)

## Sources cited (pages crawled)

1. [https://urbanetic.io/](https://urbanetic.io/) — `en`, 461 tokens, 8 env hits — keywords: `sustainable`×3, `sustainability`×2, `environment`×2, `environmental`×1
2. [https://urbanetic.io/mission](https://urbanetic.io/mission) — `en`, 607 tokens, 14 env hits — keywords: `environment`×6, `sustainable`×5, `environmental`×1, `sustainability`×1, `energy`×1
3. [https://urbanetic.io/post/urban-sustainability-and-the-city-as-a-service](https://urbanetic.io/post/urban-sustainability-and-the-city-as-a-service) — `en`, 698 tokens, 11 env hits — keywords: `sustainability`×5, `environmental`×3, `pollution`×1, `waste`×1, `sustainable`×1
4. [https://urbanetic.io/post/simulation-driven-planning-for-development-of-economically-feasible-sustainable-cities](https://urbanetic.io/post/simulation-driven-planning-for-development-of-economically-feasible-sustainable-cities) — `en`, 1,180 tokens, 19 env hits — keywords: `environmental`×10, `sustainable`×3, `sustainability`×3, `pollution`×1, `waste`×1, `environmentally`×1
5. [https://urbanetic.io/post/urbanetic-shares-its-technology-to-shape-phnom-penh-as-a-sustainable-city-by-2030](https://urbanetic.io/post/urbanetic-shares-its-technology-to-shape-phnom-penh-as-a-sustainable-city-by-2030) — `en`, 651 tokens, 12 env hits — keywords: `sustainable`×5, `environment`×5, `environments`×1, `environmental`×1
6. [https://urbanetic.io/solutions](https://urbanetic.io/solutions) — `en`, 188 tokens, 2 env hits — keywords: `sustainable`×1, `environment`×1
7. [https://urbanetic.io/exploring-camden](https://urbanetic.io/exploring-camden) — `en`, 41 tokens, 0 env hits
8. [https://urbanetic.io/news-and-views](https://urbanetic.io/news-and-views) — `en`, 151 tokens, 5 env hits — keywords: `sustainable`×3, `environment`×1, `sustainability`×1
9. [https://urbanetic.io/infrafab](https://urbanetic.io/infrafab) — `en`, 351 tokens, 3 env hits — keywords: `carbon`×2, `energy`×1
10. [https://urbanetic.io/koh-pich-walkthrough](https://urbanetic.io/koh-pich-walkthrough) — `en`, 69 tokens, 0 env hits
11. [https://urbanetic.io/people](https://urbanetic.io/people) — `en`, 471 tokens, 5 env hits — keywords: `environment`×2, `sustainability`×1, `environmental`×1, `energy`×1
12. [https://urbanetic.io/north-melbourne-preview](https://urbanetic.io/north-melbourne-preview) — `en`, 344 tokens, 5 env hits — keywords: `natural`×1, `environments`×1, `environment`×1, `sustainability`×1, `ecologies`×1
13. [https://urbanetic.io/petaling-jaya](https://urbanetic.io/petaling-jaya) — `en`, 57 tokens, 0 env hits
14. [https://urbanetic.io/putrajaya-green-city](https://urbanetic.io/putrajaya-green-city) — `en`, 93 tokens, 11 env hits — keywords: `energy`×3, `carbon`×3, `conservation`×2, `emission`×2, `sustainable`×1
15. [https://urbanetic.io/parametric-visualisation](https://urbanetic.io/parametric-visualisation) — `en`, 228 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 22
- `environment` × 18
- `environmental` × 17
- `sustainability` × 14
- `energy` × 6
- `carbon` × 5
- `pollution` × 2
- `waste` × 2
- `environments` × 2
- `conservation` × 2
- `emission` × 2
- `environmentally` × 1
- `natural` × 1
- `ecologies` × 1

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
