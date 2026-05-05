# Word Count Report: https://www.nimbushomes.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 18,907
- **env_word_count:** 25
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://nimbushomes.com/](https://nimbushomes.com/)

## Sources cited (pages crawled)

1. [https://nimbushomes.com/](https://nimbushomes.com/) — `en`, 441 tokens, 0 env hits
2. [https://nimbushomes.com/sg/supporting-pages/about-us](https://nimbushomes.com/sg/supporting-pages/about-us) — `en`, 983 tokens, 0 env hits
3. [https://nimbushomes.com/au/supporting-pages-au/about-us](https://nimbushomes.com/au/supporting-pages-au/about-us) — `en`, 879 tokens, 0 env hits
4. [https://nimbushomes.com/sg/service-page/steaming-upholstery-cleaning](https://nimbushomes.com/sg/service-page/steaming-upholstery-cleaning) — `en`, 1,393 tokens, 3 env hits — keywords: `air`×2, `climate`×1
5. [https://nimbushomes.com/sg/service-page/all-service](https://nimbushomes.com/sg/service-page/all-service) — `en`, 752 tokens, 1 env hits — keywords: `air`×1
6. [https://nimbushomes.com/sg/service-page/deep-cleaning](https://nimbushomes.com/sg/service-page/deep-cleaning) — `en`, 2,811 tokens, 0 env hits
7. [https://nimbushomes.com/sg/service-page/house-cleaning-service](https://nimbushomes.com/sg/service-page/house-cleaning-service) — `en`, 1,957 tokens, 3 env hits — keywords: `environment`×1, `climate`×1, `air`×1
8. [https://nimbushomes.com/sg/service-page/moving-in-and-moving-out-cleaning](https://nimbushomes.com/sg/service-page/moving-in-and-moving-out-cleaning) — `en`, 2,625 tokens, 3 env hits — keywords: `environment`×3
9. [https://nimbushomes.com/sg/service-page/house-moving-services](https://nimbushomes.com/sg/service-page/house-moving-services) — `?`, 0 tokens, 0 env hits
10. [https://nimbushomes.com/sg/service-page/mould-removal-services](https://nimbushomes.com/sg/service-page/mould-removal-services) — `en`, 1,805 tokens, 9 env hits — keywords: `environment`×2, `water-based`×2, `environments`×1, `environmentally`×1, `water`×1, `environmental`×1, `contamination`×1
11. [https://nimbushomes.com/au/home](https://nimbushomes.com/au/home) — `en`, 728 tokens, 0 env hits
12. [https://nimbushomes.com/sg/home](https://nimbushomes.com/sg/home) — `en`, 1,544 tokens, 2 env hits — keywords: `environment`×1, `eco-friendly`×1
13. [https://nimbushomes.com/sg/blog](https://nimbushomes.com/sg/blog) — `en`, 1,973 tokens, 4 env hits — keywords: `water`×1, `preserving`×1, `recycle`×1, `waste`×1
14. [https://nimbushomes.com/sg/supporting-pages/whatsapp-us](https://nimbushomes.com/sg/supporting-pages/whatsapp-us) — `en`, 10 tokens, 0 env hits
15. [https://nimbushomes.com/au/service-pages-au/airbnb-cleaning](https://nimbushomes.com/au/service-pages-au/airbnb-cleaning) — `en`, 1,006 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 7
- `air` × 4
- `climate` × 2
- `water-based` × 2
- `water` × 2
- `environments` × 1
- `environmentally` × 1
- `environmental` × 1
- `contamination` × 1
- `eco-friendly` × 1
- `preserving` × 1
- `recycle` × 1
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
