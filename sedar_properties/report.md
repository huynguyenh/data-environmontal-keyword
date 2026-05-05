# Word Count Report: https://www.sedarproperties.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,858
- **env_word_count:** 91
- **env_orientation_raw:** 1.87%

## Multi-language alternates declared by site

- `en` → [https://sedarproperties.com/](https://sedarproperties.com/)

## Sources cited (pages crawled)

1. [https://sedarproperties.com/](https://sedarproperties.com/) — `en`, 160 tokens, 4 env hits — keywords: `environment`×2, `natural`×2
2. [https://sedarproperties.com/sustainability](https://sedarproperties.com/sustainability) — `en`, 1,064 tokens, 73 env hits — keywords: `carbon`×18, `energy`×15, `emissions`×10, `sustainability`×9, `environmental`×4, `climate`×4, `environment`×3, `waste`×3, `conservation`×3, `sustainable`×2, `wastage`×1, `natural`×1
3. [https://sedarproperties.com/about](https://sedarproperties.com/about) — `en`, 1,091 tokens, 3 env hits — keywords: `environmental`×1, `environment`×1, `sustainable`×1
4. [https://sedarproperties.com/home](https://sedarproperties.com/home) — `en`, 160 tokens, 4 env hits — keywords: `environment`×2, `natural`×2
5. [https://sedarproperties.com/projects](https://sedarproperties.com/projects) — `en`, 68 tokens, 0 env hits
6. [https://sedarproperties.com/news](https://sedarproperties.com/news) — `en`, 93 tokens, 0 env hits
7. [https://sedarproperties.com/projects/remarkables-residences](https://sedarproperties.com/projects/remarkables-residences) — `en`, 349 tokens, 4 env hits — keywords: `environment`×2, `natural`×1, `landscaping`×1
8. [https://sedarproperties.com/projects/bellfield-estate](https://sedarproperties.com/projects/bellfield-estate) — `en`, 478 tokens, 2 env hits — keywords: `landscaping`×1, `natural`×1
9. [https://sedarproperties.com/projects/pakuranga-plaza](https://sedarproperties.com/projects/pakuranga-plaza) — `en`, 478 tokens, 1 env hits — keywords: `environment`×1
10. [https://sedarproperties.com/projects?author=64e4412c95f90f4e03c6bfc6](https://sedarproperties.com/projects?author=64e4412c95f90f4e03c6bfc6) — `en`, 68 tokens, 0 env hits
11. [https://sedarproperties.com/news/blog-post-title-one-xsm3f](https://sedarproperties.com/news/blog-post-title-one-xsm3f) — `en`, 186 tokens, 0 env hits
12. [https://sedarproperties.com/news?author=64e4412c95f90f4e03c6bfc6](https://sedarproperties.com/news?author=64e4412c95f90f4e03c6bfc6) — `en`, 93 tokens, 0 env hits
13. [https://sedarproperties.com/news/blog-post-title-two-hd8ca](https://sedarproperties.com/news/blog-post-title-two-hd8ca) — `en`, 192 tokens, 0 env hits
14. [https://sedarproperties.com/news/blog-post-title-three-n6pjz](https://sedarproperties.com/news/blog-post-title-three-n6pjz) — `en`, 192 tokens, 0 env hits
15. [https://sedarproperties.com/news/blog-post-title-four-zpdat](https://sedarproperties.com/news/blog-post-title-four-zpdat) — `en`, 186 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 18
- `energy` × 15
- `environment` × 11
- `emissions` × 10
- `sustainability` × 9
- `natural` × 7
- `environmental` × 5
- `climate` × 4
- `sustainable` × 3
- `waste` × 3
- `conservation` × 3
- `landscaping` × 2
- `wastage` × 1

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
