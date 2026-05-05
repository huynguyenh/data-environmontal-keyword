# Word Count Report: https://www.amili.asia

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 16,444
- **env_word_count:** 35
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `en` → [https://amili.asia/](https://amili.asia/)

## Sources cited (pages crawled)

1. [https://amili.asia/](https://amili.asia/) — `en`, 1,504 tokens, 6 env hits — keywords: `energy`×3, `environment`×3
2. [https://amili.asia/about](https://amili.asia/about) — `en`, 7 tokens, 0 env hits
3. [https://amili.asia/products/brain-and-cognitive-health](https://amili.asia/products/brain-and-cognitive-health) — `en`, 563 tokens, 3 env hits — keywords: `energy`×3
4. [https://amili.asia/products/complete-health](https://amili.asia/products/complete-health) — `en`, 563 tokens, 3 env hits — keywords: `energy`×3
5. [https://amili.asia/products](https://amili.asia/products) — `mixed`, 105 tokens, 0 env hits
6. [https://amili.asia/products/digestive-health](https://amili.asia/products/digestive-health) — `en`, 563 tokens, 3 env hits — keywords: `energy`×3
7. [https://amili.asia/products/immune-metabolic-health](https://amili.asia/products/immune-metabolic-health) — `en`, 563 tokens, 3 env hits — keywords: `energy`×3
8. [https://amili.asia/microbiome-restoration-therapy](https://amili.asia/microbiome-restoration-therapy) — `en`, 2,239 tokens, 1 env hits — keywords: `environment`×1
9. [https://amili.asia/blog](https://amili.asia/blog) — `en`, 408 tokens, 1 env hits — keywords: `energy`×1
10. [https://amili.asia/probiotics](https://amili.asia/probiotics) — `en`, 2,386 tokens, 9 env hits — keywords: `energy`×7, `environment`×2
11. [https://amili.asia/donor-programs](https://amili.asia/donor-programs) — `en`, 2,063 tokens, 0 env hits
12. [https://amili.asia/amili-analytics](https://amili.asia/amili-analytics) — `en`, 1,332 tokens, 0 env hits
13. [https://amili.asia/amili-health](https://amili.asia/amili-health) — `en`, 803 tokens, 1 env hits — keywords: `energy`×1
14. [https://amili.asia/gut-health-test](https://amili.asia/gut-health-test) — `en`, 2,292 tokens, 4 env hits — keywords: `environment`×2, `environments`×1, `energy`×1
15. [https://amili.asia/partners](https://amili.asia/partners) — `en`, 1,053 tokens, 1 env hits — keywords: `waterway`×1

## Env-word breakdown (matched, in original language)

- `energy` × 25
- `environment` × 8
- `environments` × 1
- `waterway` × 1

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
