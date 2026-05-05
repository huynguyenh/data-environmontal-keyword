# Word Count Report: https://www.itaskgroup.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,461
- **env_word_count:** 15
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://itaskgroup.com/](https://itaskgroup.com/)

## Sources cited (pages crawled)

1. [https://itaskgroup.com/](https://itaskgroup.com/) — `en`, 774 tokens, 0 env hits
2. [https://itaskgroup.com/about-us](https://itaskgroup.com/about-us) — `en`, 448 tokens, 4 env hits — keywords: `landscaping`×3, `environmental`×1
3. [https://itaskgroup.com/smart-restroom-solution](https://itaskgroup.com/smart-restroom-solution) — `en`, 471 tokens, 5 env hits — keywords: `air`×3, `environments`×2
4. [https://itaskgroup.com/icleaner-app](https://itaskgroup.com/icleaner-app) — `en`, 228 tokens, 0 env hits
5. [https://itaskgroup.com/smart-facilities-management](https://itaskgroup.com/smart-facilities-management) — `en`, 451 tokens, 5 env hits — keywords: `environmental`×2, `environments`×2, `air`×1
6. [https://itaskgroup.com/testimonials](https://itaskgroup.com/testimonials) — `en`, 247 tokens, 0 env hits
7. [https://itaskgroup.com/admin-portal](https://itaskgroup.com/admin-portal) — `en`, 249 tokens, 0 env hits
8. [https://itaskgroup.com/cleaning-management-system](https://itaskgroup.com/cleaning-management-system) — `en`, 822 tokens, 1 env hits — keywords: `environmental`×1
9. [https://itaskgroup.com/schedule-free-demo](https://itaskgroup.com/schedule-free-demo) — `en`, 63 tokens, 0 env hits
10. [https://itaskgroup.com/client-portal](https://itaskgroup.com/client-portal) — `en`, 227 tokens, 0 env hits
11. [https://itaskgroup.com/rtelements_pro/service-step-2-2](https://itaskgroup.com/rtelements_pro/service-step-2-2) — `en`, 101 tokens, 0 env hits
12. [https://itaskgroup.com/rtelements_pro/service-step-3-2](https://itaskgroup.com/rtelements_pro/service-step-3-2) — `en`, 101 tokens, 0 env hits
13. [https://itaskgroup.com/rtelements_pro/service-step-1-2](https://itaskgroup.com/rtelements_pro/service-step-1-2) — `en`, 101 tokens, 0 env hits
14. [https://itaskgroup.com/rtelements_pro/service-step-3](https://itaskgroup.com/rtelements_pro/service-step-3) — `en`, 89 tokens, 0 env hits
15. [https://itaskgroup.com/rtelements_pro/service-step-2](https://itaskgroup.com/rtelements_pro/service-step-2) — `en`, 89 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 4
- `environments` × 4
- `air` × 4
- `landscaping` × 3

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
