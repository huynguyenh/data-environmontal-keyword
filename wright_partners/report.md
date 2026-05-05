# Word Count Report: https://www.wright.partners

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,764
- **env_word_count:** 25
- **env_orientation_raw:** 0.43%

## Multi-language alternates declared by site

- `en` → [https://wright.partners/](https://wright.partners/)

## Sources cited (pages crawled)

1. [https://wright.partners/](https://wright.partners/) — `en`, 549 tokens, 3 env hits — keywords: `sustainable`×1, `climate`×1, `environments`×1
2. [https://wright.partners/our-team](https://wright.partners/our-team) — `en`, 537 tokens, 4 env hits — keywords: `environments`×2, `sustainable`×1, `environment`×1
3. [https://wright.partners/wright-partners-portfolio](https://wright.partners/wright-partners-portfolio) — `en`, 656 tokens, 10 env hits — keywords: `energy`×5, `sustainable`×2, `emissions`×1, `waste`×1, `environment`×1
4. [https://wright.partners/cvl](https://wright.partners/cvl) — `en`, 593 tokens, 1 env hits — keywords: `environments`×1
5. [https://wright.partners/resources-news](https://wright.partners/resources-news) — `en`, 520 tokens, 2 env hits — keywords: `sustainability`×1, `carbon`×1
6. [https://wright.partners/hearing-from-founders-crafting-your-startup-on-a-hill-vision-over-weekends](https://wright.partners/hearing-from-founders-crafting-your-startup-on-a-hill-vision-over-weekends) — `en`, 716 tokens, 1 env hits — keywords: `recharge`×1
7. [https://wright.partners/news](https://wright.partners/news) — `en`, 495 tokens, 0 env hits
8. [https://wright.partners/knowledge](https://wright.partners/knowledge) — `en`, 88 tokens, 0 env hits
9. [https://wright.partners/knowledge/i0wibddavf5os3g9f5lkyifirrimkx](https://wright.partners/knowledge/i0wibddavf5os3g9f5lkyifirrimkx) — `en`, 73 tokens, 0 env hits
10. [https://wright.partners/knowledge/venture-building-self-assessment](https://wright.partners/knowledge/venture-building-self-assessment) — `en`, 103 tokens, 0 env hits
11. [https://wright.partners/knowledge/blog-post-title-one-l2aed](https://wright.partners/knowledge/blog-post-title-one-l2aed) — `en`, 43 tokens, 0 env hits
12. [https://wright.partners/join-us](https://wright.partners/join-us) — `en`, 384 tokens, 0 env hits
13. [https://wright.partners/portfolio](https://wright.partners/portfolio) — `en`, 431 tokens, 1 env hits — keywords: `sustainable`×1
14. [https://wright.partners/backup-temp-page](https://wright.partners/backup-temp-page) — `en`, 27 tokens, 0 env hits
15. [https://wright.partners/home](https://wright.partners/home) — `en`, 549 tokens, 3 env hits — keywords: `sustainable`×1, `climate`×1, `environments`×1

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `environments` × 5
- `energy` × 5
- `climate` × 2
- `environment` × 2
- `emissions` × 1
- `waste` × 1
- `sustainability` × 1
- `carbon` × 1
- `recharge` × 1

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
