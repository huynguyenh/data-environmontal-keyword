# Word Count Report: https://www.smash.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 24,038
- **env_word_count:** 28
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://smash.vc/](https://smash.vc/)

## Sources cited (pages crawled)

1. [https://smash.vc/](https://smash.vc/) — `en`, 396 tokens, 0 env hits
2. [https://smash.vc/about](https://smash.vc/about) — `en`, 155 tokens, 0 env hits
3. [https://smash.vc/ftc-disclosure](https://smash.vc/ftc-disclosure) — `en`, 183 tokens, 1 env hits — keywords: `preserve`×1
4. [https://smash.vc/sitemap](https://smash.vc/sitemap) — `en`, 75 tokens, 0 env hits
5. [https://smash.vc/search-fund](https://smash.vc/search-fund) — `en`, 4,123 tokens, 2 env hits — keywords: `sustainable`×1, `energy`×1
6. [https://smash.vc/private-lending](https://smash.vc/private-lending) — `en`, 744 tokens, 1 env hits — keywords: `environment`×1
7. [https://smash.vc/blog](https://smash.vc/blog) — `en`, 693 tokens, 0 env hits
8. [https://smash.vc/apply](https://smash.vc/apply) — `en`, 62 tokens, 0 env hits
9. [https://smash.vc/startup-newsletter](https://smash.vc/startup-newsletter) — `en`, 3,658 tokens, 0 env hits
10. [https://smash.vc/productivity-hacks](https://smash.vc/productivity-hacks) — `en`, 3,948 tokens, 16 env hits — keywords: `energy`×12, `water`×1, `natural`×1, `air`×1, `wasted`×1
11. [https://smash.vc/saas-product-validation](https://smash.vc/saas-product-validation) — `en`, 1,649 tokens, 1 env hits — keywords: `waste`×1
12. [https://smash.vc/productivity-apps](https://smash.vc/productivity-apps) — `en`, 2,150 tokens, 1 env hits — keywords: `waste`×1
13. [https://smash.vc/productivity-tips-for-startups](https://smash.vc/productivity-tips-for-startups) — `en`, 1,331 tokens, 2 env hits — keywords: `wasted`×1, `waste`×1
14. [https://smash.vc/best-saas-link-building-services](https://smash.vc/best-saas-link-building-services) — `en`, 3,213 tokens, 4 env hits — keywords: `sustainable`×3, `environment`×1
15. [https://smash.vc/due-diligence-services](https://smash.vc/due-diligence-services) — `en`, 1,658 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 13
- `sustainable` × 4
- `waste` × 3
- `environment` × 2
- `wasted` × 2
- `preserve` × 1
- `water` × 1
- `natural` × 1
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
