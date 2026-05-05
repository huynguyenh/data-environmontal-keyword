# Word Count Report: https://www.metlife.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,743
- **env_word_count:** 122
- **env_orientation_raw:** 1.25%

## Multi-language alternates declared by site

- `en` → [https://metlife.com/](https://metlife.com/)

## Sources cited (pages crawled)

1. [https://metlife.com/](https://metlife.com/) — `en`, 557 tokens, 0 env hits
2. [https://metlife.com/sustainability/resource-center/frameworks](https://metlife.com/sustainability/resource-center/frameworks) — `en`, 197 tokens, 17 env hits — keywords: `sustainability`×16, `environmental`×1
3. [https://metlife.com/about-us/our-purpose/our-customers](https://metlife.com/about-us/our-purpose/our-customers) — `en`, 531 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://metlife.com/sustainability/MetLife-Foundation/volunteer](https://metlife.com/sustainability/MetLife-Foundation/volunteer) — `en`, 273 tokens, 3 env hits — keywords: `sustainability`×3
5. [https://metlife.com/about-us/corporate-governance/ai](https://metlife.com/about-us/corporate-governance/ai) — `en`, 312 tokens, 0 env hits
6. [https://metlife.com/about-us/corporate-governance/corporate-conduct](https://metlife.com/about-us/corporate-governance/corporate-conduct) — `en`, 864 tokens, 0 env hits
7. [https://metlife.com/about-us/corporate-governance](https://metlife.com/about-us/corporate-governance) — `en`, 249 tokens, 0 env hits
8. [https://metlife.com/about-us/corporate-profile/global-procurement](https://metlife.com/about-us/corporate-profile/global-procurement) — `?`, 0 tokens, 0 env hits
9. [https://metlife.com/sustainability/resource-center](https://metlife.com/sustainability/resource-center) — `en`, 736 tokens, 47 env hits — keywords: `sustainability`×19, `environmental`×11, `environment`×3, `climate`×3, `sustainable`×3, `energy`×2, `water`×2, `waste`×2, `conservation`×1, `emissions`×1
10. [https://metlife.com/sustainability/resource-center/social](https://metlife.com/sustainability/resource-center/social) — `en`, 3,929 tokens, 45 env hits — keywords: `sustainability`×27, `environmental`×8, `environment`×3, `natural`×2, `climate`×2, `sustainable`×2, `air`×1
11. [https://metlife.com/sustainability/MetLife-Foundation/resources](https://metlife.com/sustainability/MetLife-Foundation/resources) — `en`, 304 tokens, 4 env hits — keywords: `sustainability`×4
12. [https://metlife.com/sustainability/MetLife-Foundation/news-and-media](https://metlife.com/sustainability/MetLife-Foundation/news-and-media) — `en`, 230 tokens, 3 env hits — keywords: `sustainability`×3
13. [https://metlife.com/about-us/corporate-profile/affiliates](https://metlife.com/about-us/corporate-profile/affiliates) — `en`, 358 tokens, 0 env hits
14. [https://metlife.com/about-us/real-people-making-real-impact-series](https://metlife.com/about-us/real-people-making-real-impact-series) — `en`, 449 tokens, 2 env hits — keywords: `sustainability`×1, `environment`×1
15. [https://metlife.com/about-us/corporate-profile/ratings](https://metlife.com/about-us/corporate-profile/ratings) — `en`, 754 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 74
- `environmental` × 20
- `environment` × 7
- `climate` × 5
- `sustainable` × 5
- `energy` × 2
- `water` × 2
- `waste` × 2
- `natural` × 2
- `conservation` × 1
- `emissions` × 1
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
