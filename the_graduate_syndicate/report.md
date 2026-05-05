# Word Count Report: https://www.thegraduatesyndicate.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,011
- **env_word_count:** 14
- **env_orientation_raw:** 0.35%

## Multi-language alternates declared by site

- `en` → [https://thegraduatesyndicate.com/](https://thegraduatesyndicate.com/)

## Sources cited (pages crawled)

1. [https://thegraduatesyndicate.com/](https://thegraduatesyndicate.com/) — `en`, 81 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://thegraduatesyndicate.com/about-hayden](https://thegraduatesyndicate.com/about-hayden) — `en`, 196 tokens, 0 env hits
3. [https://thegraduatesyndicate.com/portfolio-1](https://thegraduatesyndicate.com/portfolio-1) — `en`, 846 tokens, 5 env hits — keywords: `energy`×1, `waste`×1, `contamination`×1, `water`×1, `emissions`×1
4. [https://thegraduatesyndicate.com/team](https://thegraduatesyndicate.com/team) — `en`, 413 tokens, 0 env hits
5. [https://thegraduatesyndicate.com/work-hayden](https://thegraduatesyndicate.com/work-hayden) — `mixed`, 301 tokens, 0 env hits
6. [https://thegraduatesyndicate.com/blog-hayden](https://thegraduatesyndicate.com/blog-hayden) — `ca`, 254 tokens, 0 env hits
7. [https://thegraduatesyndicate.com/blog-hayden/2014/9/16/inspiration-paris-pcjpn](https://thegraduatesyndicate.com/blog-hayden/2014/9/16/inspiration-paris-pcjpn) — `ca`, 125 tokens, 0 env hits
8. [https://thegraduatesyndicate.com/blog-hayden/2014/9/9/mid-century-classics-dxzgz](https://thegraduatesyndicate.com/blog-hayden/2014/9/9/mid-century-classics-dxzgz) — `mixed`, 54 tokens, 0 env hits
9. [https://thegraduatesyndicate.com/blog-hayden/2014/8/25/ceramics-kmpps](https://thegraduatesyndicate.com/blog-hayden/2014/8/25/ceramics-kmpps) — `mixed`, 34 tokens, 0 env hits
10. [https://thegraduatesyndicate.com/blog-hayden/2014/9/16/project-bryant-hill-xmxd9](https://thegraduatesyndicate.com/blog-hayden/2014/9/16/project-bryant-hill-xmxd9) — `en`, 77 tokens, 0 env hits
11. [https://thegraduatesyndicate.com/advisors](https://thegraduatesyndicate.com/advisors) — `en`, 125 tokens, 0 env hits
12. [https://thegraduatesyndicate.com/home](https://thegraduatesyndicate.com/home) — `en`, 81 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://thegraduatesyndicate.com/portfolio](https://thegraduatesyndicate.com/portfolio) — `en`, 573 tokens, 3 env hits — keywords: `energy`×1, `contamination`×1, `water`×1
14. [https://thegraduatesyndicate.com/portfolio-backup-jan-5](https://thegraduatesyndicate.com/portfolio-backup-jan-5) — `en`, 828 tokens, 4 env hits — keywords: `energy`×1, `contamination`×1, `water`×1, `environmental`×1
15. [https://thegraduatesyndicate.com/hire-us-hayden](https://thegraduatesyndicate.com/hire-us-hayden) — `en`, 23 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 3
- `contamination` × 3
- `water` × 3
- `sustainable` × 2
- `waste` × 1
- `emissions` × 1
- `environmental` × 1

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
