# Word Count Report: https://www.lhngroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,523
- **env_word_count:** 81
- **env_orientation_raw:** 1.08%

## Multi-language alternates declared by site

- `en` → [https://www.lhngroup.com/](https://www.lhngroup.com/)

## Sources cited (pages crawled)

1. [https://lhngroup.com/](https://lhngroup.com/) — `en`, 749 tokens, 12 env hits — keywords: `energy`×5, `sustainable`×3, `solar`×2, `sustainability`×1, `environment`×1
2. [https://lhngroup.com/about-us/corporate-structure](https://lhngroup.com/about-us/corporate-structure) — `en`, 312 tokens, 10 env hits — keywords: `energy`×7, `environments`×3
3. [https://lhngroup.com/about-us/corporate-structure/facilities-management/energy-subsidiary](https://lhngroup.com/about-us/corporate-structure/facilities-management/energy-subsidiary) — `?`, 0 tokens, 0 env hits
4. [https://lhngroup.com/sustainability-csr](https://lhngroup.com/sustainability-csr) — `en`, 2,079 tokens, 33 env hits — keywords: `sustainability`×21, `waste`×8, `recycling`×4
5. [https://lhngroup.com/about-us/history/milestones](https://lhngroup.com/about-us/history/milestones) — `en`, 733 tokens, 0 env hits
6. [https://lhngroup.com/about-us/history/overview](https://lhngroup.com/about-us/history/overview) — `en`, 339 tokens, 1 env hits — keywords: `sustainable`×1
7. [https://lhngroup.com/about-us/our-people/board-of-directors](https://lhngroup.com/about-us/our-people/board-of-directors) — `en`, 1,491 tokens, 9 env hits — keywords: `sustainability`×5, `environmental`×1, `energy`×1, `carbon`×1, `waterloo`×1
8. [https://lhngroup.com/about-us/corporate-structure/facilities-management](https://lhngroup.com/about-us/corporate-structure/facilities-management) — `en`, 148 tokens, 2 env hits — keywords: `energy`×1, `landscaping`×1
9. [https://lhngroup.com/about-us/vision-mission-core-values](https://lhngroup.com/about-us/vision-mission-core-values) — `en`, 125 tokens, 1 env hits — keywords: `environments`×1
10. [https://lhngroup.com/about-us/our-people/senior-management](https://lhngroup.com/about-us/our-people/senior-management) — `en`, 911 tokens, 9 env hits — keywords: `sustainability`×6, `environmental`×3
11. [https://lhngroup.com/about-us/our-people/employees/life-at-lhn-group](https://lhngroup.com/about-us/our-people/employees/life-at-lhn-group) — `en`, 196 tokens, 2 env hits — keywords: `environment`×2
12. [https://lhngroup.com/about-us/corporate-structure/space-optimisation-business](https://lhngroup.com/about-us/corporate-structure/space-optimisation-business) — `en`, 325 tokens, 1 env hits — keywords: `environments`×1
13. [https://lhngroup.com/transforming-space-building-sustainable-value](https://lhngroup.com/transforming-space-building-sustainable-value) — `?`, 0 tokens, 0 env hits
14. [https://lhngroup.com/about-us/our-people](https://lhngroup.com/about-us/our-people) — `en`, 7 tokens, 0 env hits
15. [https://lhngroup.com/about-us/our-people/employees](https://lhngroup.com/about-us/our-people/employees) — `en`, 108 tokens, 1 env hits — keywords: `environment`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 33
- `energy` × 14
- `waste` × 8
- `environments` × 5
- `environment` × 4
- `sustainable` × 4
- `recycling` × 4
- `environmental` × 4
- `solar` × 2
- `carbon` × 1
- `waterloo` × 1
- `landscaping` × 1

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
