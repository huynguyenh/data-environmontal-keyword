# Word Count Report: https://www.aeroflexgroup.in

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,845
- **env_word_count:** 17
- **env_orientation_raw:** 0.17%

## Multi-language alternates declared by site

- `en` → [https://aeroflexgroup.in/](https://aeroflexgroup.in/)

## Sources cited (pages crawled)

1. [https://aeroflexgroup.in/](https://aeroflexgroup.in/) — `en`, 487 tokens, 1 env hits — keywords: `sustainable`×1
2. [https://aeroflexgroup.in/about-2](https://aeroflexgroup.in/about-2) — `en`, 485 tokens, 0 env hits
3. [https://aeroflexgroup.in/about-3](https://aeroflexgroup.in/about-3) — `en`, 420 tokens, 0 env hits
4. [https://aeroflexgroup.in/about-4](https://aeroflexgroup.in/about-4) — `en`, 243 tokens, 0 env hits
5. [https://aeroflexgroup.in/who-we-are](https://aeroflexgroup.in/who-we-are) — `en`, 308 tokens, 1 env hits — keywords: `sustainable`×1
6. [https://aeroflexgroup.in/financial-services](https://aeroflexgroup.in/financial-services) — `en`, 367 tokens, 0 env hits
7. [https://aeroflexgroup.in/tech-enabled-utility-industrial-services](https://aeroflexgroup.in/tech-enabled-utility-industrial-services) — `en`, 398 tokens, 2 env hits — keywords: `environments`×1, `energy`×1
8. [https://aeroflexgroup.in/news](https://aeroflexgroup.in/news) — `en`, 544 tokens, 2 env hits — keywords: `energy`×2
9. [https://aeroflexgroup.in/investor-relations](https://aeroflexgroup.in/investor-relations) — `en`, 4,631 tokens, 5 env hits — keywords: `preservation`×4, `environment`×1
10. [https://aeroflexgroup.in/advanced-manufacturing](https://aeroflexgroup.in/advanced-manufacturing) — `en`, 404 tokens, 0 env hits
11. [https://aeroflexgroup.in/international-trade-strategic-partnerships](https://aeroflexgroup.in/international-trade-strategic-partnerships) — `en`, 325 tokens, 0 env hits
12. [https://aeroflexgroup.in/businesses](https://aeroflexgroup.in/businesses) — `en`, 319 tokens, 0 env hits
13. [https://aeroflexgroup.in/startup-investments-innovation-initiatives](https://aeroflexgroup.in/startup-investments-innovation-initiatives) — `en`, 335 tokens, 3 env hits — keywords: `sustainable`×2, `environmental`×1
14. [https://aeroflexgroup.in/get-funded](https://aeroflexgroup.in/get-funded) — `en`, 248 tokens, 0 env hits
15. [https://aeroflexgroup.in/strategic-investments-ma](https://aeroflexgroup.in/strategic-investments-ma) — `en`, 331 tokens, 3 env hits — keywords: `sustainable`×3

## Env-word breakdown (matched, in original language)

- `sustainable` × 7
- `preservation` × 4
- `energy` × 3
- `environments` × 1
- `environment` × 1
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
