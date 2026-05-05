# Word Count Report: https://www.lunarstation.space

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,269
- **env_word_count:** 43
- **env_orientation_raw:** 0.82%

## Multi-language alternates declared by site

- `en` → [https://lunarstation.space/](https://lunarstation.space/)

## Sources cited (pages crawled)

1. [https://lunarstation.space/](https://lunarstation.space/) — `en`, 248 tokens, 3 env hits — keywords: `environments`×3
2. [https://lunarstation.space/post/every-type-of-mission-matters](https://lunarstation.space/post/every-type-of-mission-matters) — `en`, 57 tokens, 0 env hits
3. [https://lunarstation.space/post/lunar-resources-registry-has-collector-quality-map-of-the-moon-with-updated-missions](https://lunarstation.space/post/lunar-resources-registry-has-collector-quality-map-of-the-moon-with-updated-missions) — `en`, 391 tokens, 1 env hits — keywords: `preserve`×1
4. [https://lunarstation.space/post/lunar-station-talks-about-astropreneurism-with-soonish](https://lunarstation.space/post/lunar-station-talks-about-astropreneurism-with-soonish) — `en`, 138 tokens, 0 env hits
5. [https://lunarstation.space/post/more-about-digital-twinning](https://lunarstation.space/post/more-about-digital-twinning) — `en`, 57 tokens, 1 env hits — keywords: `environments`×1
6. [https://lunarstation.space/company](https://lunarstation.space/company) — `en`, 545 tokens, 2 env hits — keywords: `environments`×2
7. [https://lunarstation.space/industries-use-cases](https://lunarstation.space/industries-use-cases) — `en`, 384 tokens, 5 env hits — keywords: `environments`×4, `environmental`×1
8. [https://lunarstation.space/products](https://lunarstation.space/products) — `en`, 849 tokens, 13 env hits — keywords: `environments`×11, `environmental`×1, `environment`×1
9. [https://lunarstation.space/commercial-solutions](https://lunarstation.space/commercial-solutions) — `en`, 193 tokens, 1 env hits — keywords: `energy`×1
10. [https://lunarstation.space/blog](https://lunarstation.space/blog) — `en`, 1,423 tokens, 9 env hits — keywords: `environments`×4, `environment`×3, `water`×1, `natural`×1
11. [https://lunarstation.space/government-defense](https://lunarstation.space/government-defense) — `en`, 303 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
12. [https://lunarstation.space/capabilities](https://lunarstation.space/capabilities) — `en`, 396 tokens, 4 env hits — keywords: `environments`×2, `environment`×1, `environmental`×1
13. [https://lunarstation.space/post/lunar-station-participates-in-the-nasa-clps-survive-the-night-technology-workshop](https://lunarstation.space/post/lunar-station-participates-in-the-nasa-clps-survive-the-night-technology-workshop) — `en`, 113 tokens, 0 env hits
14. [https://lunarstation.space/post/intuitive-machines-uses-lunar-station-technology](https://lunarstation.space/post/intuitive-machines-uses-lunar-station-technology) — `en`, 72 tokens, 0 env hits
15. [https://lunarstation.space/post/contributing-to-the-future-vision-of-the-moon](https://lunarstation.space/post/contributing-to-the-future-vision-of-the-moon) — `en`, 100 tokens, 1 env hits — keywords: `sustainable`×1

## Env-word breakdown (matched, in original language)

- `environments` × 29
- `environment` × 6
- `environmental` × 3
- `preserve` × 1
- `energy` × 1
- `water` × 1
- `natural` × 1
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
