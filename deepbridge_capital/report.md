# Word Count Report: https://www.deepbridgecapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 26,664
- **env_word_count:** 32
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://deepbridgecapital.com/](https://deepbridgecapital.com/)

## Sources cited (pages crawled)

1. [https://deepbridgecapital.com/](https://deepbridgecapital.com/) — `en`, 1,343 tokens, 4 env hits — keywords: `energy`×4
2. [https://deepbridgecapital.com/about/deepbridge](https://deepbridgecapital.com/about/deepbridge) — `en`, 1,291 tokens, 3 env hits — keywords: `energy`×3
3. [https://deepbridgecapital.com/about-flexeis](https://deepbridgecapital.com/about-flexeis) — `en`, 962 tokens, 0 env hits
4. [https://deepbridgecapital.com/about/eis](https://deepbridgecapital.com/about/eis) — `en`, 1,518 tokens, 1 env hits — keywords: `energy`×1
5. [https://deepbridgecapital.com/about/looking-for-funding](https://deepbridgecapital.com/about/looking-for-funding) — `en`, 925 tokens, 3 env hits — keywords: `energy`×3
6. [https://deepbridgecapital.com/about/seis](https://deepbridgecapital.com/about/seis) — `en`, 1,481 tokens, 1 env hits — keywords: `energy`×1
7. [https://deepbridgecapital.com/about/The-Team](https://deepbridgecapital.com/about/The-Team) — `en`, 3,797 tokens, 2 env hits — keywords: `energy`×1, `natural`×1
8. [https://deepbridgecapital.com/about/business-development-team](https://deepbridgecapital.com/about/business-development-team) — `en`, 493 tokens, 0 env hits
9. [https://deepbridgecapital.com/products/deepbridge-protect](https://deepbridgecapital.com/products/deepbridge-protect) — `en`, 2,538 tokens, 1 env hits — keywords: `energy`×1
10. [https://deepbridgecapital.com/products/life-sciences-eis](https://deepbridgecapital.com/products/life-sciences-eis) — `en`, 2,782 tokens, 1 env hits — keywords: `energy`×1
11. [https://deepbridgecapital.com/about-flex](https://deepbridgecapital.com/about-flex) — `en`, 962 tokens, 0 env hits
12. [https://deepbridgecapital.com/events/future-ready-iht-planning-2026-implementing-real-world-solutions](https://deepbridgecapital.com/events/future-ready-iht-planning-2026-implementing-real-world-solutions) — `en`, 758 tokens, 0 env hits
13. [https://deepbridgecapital.com/products/deepbridge-syndicate](https://deepbridgecapital.com/products/deepbridge-syndicate) — `en`, 2,006 tokens, 1 env hits — keywords: `energy`×1
14. [https://deepbridgecapital.com/products/technology-growth-eis](https://deepbridgecapital.com/products/technology-growth-eis) — `en`, 3,059 tokens, 3 env hits — keywords: `energy`×2, `environments`×1
15. [https://deepbridgecapital.com/products/estate-planning-service](https://deepbridgecapital.com/products/estate-planning-service) — `en`, 2,749 tokens, 12 env hits — keywords: `energy`×11, `solar`×1

## Env-word breakdown (matched, in original language)

- `energy` × 29
- `natural` × 1
- `environments` × 1
- `solar` × 1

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
