# Word Count Report: https://www.jayjay.co

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** id (primary: `id`)
- **translated:** 0
- **total_word_count:** 17,948
- **env_word_count:** 16
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `id` → [https://jayjay.co/](https://jayjay.co/)

## Sources cited (pages crawled)

1. [https://jayjay.co/](https://jayjay.co/) — `id`, 1,157 tokens, 0 env hits
2. [https://jayjay.co/about-us](https://jayjay.co/about-us) — `id`, 631 tokens, 0 env hits
3. [https://jayjay.co/product-manager](https://jayjay.co/product-manager) — `id`, 1,674 tokens, 2 env hits — keywords: `sustainable`×1, `water`×1
4. [https://jayjay.co/concept-art-games-animation](https://jayjay.co/concept-art-games-animation) — `id`, 1,230 tokens, 4 env hits — keywords: `environment`×3, `environments`×1
5. [https://jayjay.co/courses-management?type=all](https://jayjay.co/courses-management?type=all) — `mixed`, 146 tokens, 0 env hits
6. [https://jayjay.co/marketing-manager](https://jayjay.co/marketing-manager) — `id`, 1,446 tokens, 0 env hits
7. [https://jayjay.co/hr-manager](https://jayjay.co/hr-manager) — `id`, 1,472 tokens, 0 env hits
8. [https://jayjay.co/3d-animator-di-maya](https://jayjay.co/3d-animator-di-maya) — `id`, 1,363 tokens, 0 env hits
9. [https://jayjay.co/graphic-designer](https://jayjay.co/graphic-designer) — `id`, 1,703 tokens, 0 env hits
10. [https://jayjay.co/ilustrasi-buku-anak](https://jayjay.co/ilustrasi-buku-anak) — `id`, 1,652 tokens, 5 env hits — keywords: `environment`×3, `air`×2
11. [https://jayjay.co/media](https://jayjay.co/media) — `id`, 296 tokens, 0 env hits
12. [https://jayjay.co/creative-director](https://jayjay.co/creative-director) — `id`, 1,427 tokens, 0 env hits
13. [https://jayjay.co/landscape-designer](https://jayjay.co/landscape-designer) — `id`, 1,894 tokens, 5 env hits — keywords: `sustainable`×3, `eco-friendly`×1, `climate`×1
14. [https://jayjay.co/courses-marketing?type=all](https://jayjay.co/courses-marketing?type=all) — `mixed`, 161 tokens, 0 env hits
15. [https://jayjay.co/e-commerce-specialist](https://jayjay.co/e-commerce-specialist) — `id`, 1,696 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 6
- `sustainable` × 4
- `air` × 2
- `water` × 1
- `environments` × 1
- `eco-friendly` × 1
- `climate` × 1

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
