# Word Count Report: https://www.thehumancapital.dev

## Summary

- **crawl_status:** partial
- **pages_crawled:** 12
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,935
- **env_word_count:** 20
- **env_orientation_raw:** 0.34%

## Multi-language alternates declared by site

- `en` → [https://thehumancapital.dev/](https://thehumancapital.dev/)

## Sources cited (pages crawled)

1. [https://thehumancapital.dev/](https://thehumancapital.dev/) — `en`, 419 tokens, 1 env hits — keywords: `energy`×1
2. [https://thehumancapital.dev/our-impact](https://thehumancapital.dev/our-impact) — `en`, 557 tokens, 4 env hits — keywords: `energy`×1, `environmental`×1, `natural`×1, `sustainable`×1
3. [https://thehumancapital.dev/who-we-are](https://thehumancapital.dev/who-we-are) — `en`, 272 tokens, 1 env hits — keywords: `sustainable`×1
4. [https://thehumancapital.dev/our-technology](https://thehumancapital.dev/our-technology) — `en`, 259 tokens, 7 env hits — keywords: `sustainable`×3, `energy`×2, `climate`×1, `sustainability`×1
5. [https://thehumancapital.dev/our-raison-detre](https://thehumancapital.dev/our-raison-detre) — `en`, 269 tokens, 2 env hits — keywords: `environment`×1, `environmental`×1
6. [https://thehumancapital.dev/our-portfolio](https://thehumancapital.dev/our-portfolio) — `en`, 940 tokens, 1 env hits — keywords: `energy`×1
7. [https://thehumancapital.dev/media-coverage](https://thehumancapital.dev/media-coverage) — `en`, 846 tokens, 0 env hits
8. [https://thehumancapital.dev/hcd](https://thehumancapital.dev/hcd) — `?`, 0 tokens, 0 env hits
9. [https://thehumancapital.dev/our-book](https://thehumancapital.dev/our-book) — `en`, 1,355 tokens, 4 env hits — keywords: `sustainable`×2, `waste`×1, `natural`×1
10. [https://thehumancapital.dev/hello-world](https://thehumancapital.dev/hello-world) — `en`, 268 tokens, 0 env hits
11. [https://thehumancapital.dev/our-media](https://thehumancapital.dev/our-media) — `en`, 80 tokens, 0 env hits
12. [https://thehumancapital.dev/anil-chintapalli](https://thehumancapital.dev/anil-chintapalli) — `en`, 402 tokens, 0 env hits
13. [https://thehumancapital.dev/category/uncategorized](https://thehumancapital.dev/category/uncategorized) — `en`, 268 tokens, 0 env hits
14. [https://thehumancapital.dev/category](https://thehumancapital.dev/category) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `energy` × 5
- `environmental` × 2
- `natural` × 2
- `climate` × 1
- `sustainability` × 1
- `environment` × 1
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
