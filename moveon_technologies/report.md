# Word Count Report: https://moveonsg.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,657
- **env_word_count:** 10
- **env_orientation_raw:** 0.12%

## Multi-language alternates declared by site

- `en` → [https://moveonsg.com/](https://moveonsg.com/)

## Sources cited (pages crawled)

1. [https://moveonsg.com/](https://moveonsg.com/) — `en`, 350 tokens, 0 env hits
2. [https://moveonsg.com/about/quality-and-certifications](https://moveonsg.com/about/quality-and-certifications) — `en`, 171 tokens, 2 env hits — keywords: `environmental`×2
3. [https://moveonsg.com/about](https://moveonsg.com/about) — `en`, 769 tokens, 1 env hits — keywords: `environment`×1
4. [https://moveonsg.com/volume-production](https://moveonsg.com/volume-production) — `en`, 386 tokens, 0 env hits
5. [https://moveonsg.com/product-prototyping](https://moveonsg.com/product-prototyping) — `en`, 369 tokens, 0 env hits
6. [https://moveonsg.com/optical-design](https://moveonsg.com/optical-design) — `en`, 304 tokens, 0 env hits
7. [https://moveonsg.com/core-processes](https://moveonsg.com/core-processes) — `en`, 1,209 tokens, 2 env hits — keywords: `environment`×1, `energy`×1
8. [https://moveonsg.com/materials](https://moveonsg.com/materials) — `en`, 653 tokens, 0 env hits
9. [https://moveonsg.com/insights](https://moveonsg.com/insights) — `en`, 290 tokens, 0 env hits
10. [https://moveonsg.com/applications](https://moveonsg.com/applications) — `en`, 606 tokens, 0 env hits
11. [https://moveonsg.com/optics](https://moveonsg.com/optics) — `en`, 847 tokens, 1 env hits — keywords: `emitter`×1
12. [https://moveonsg.com/why-choose-us](https://moveonsg.com/why-choose-us) — `en`, 654 tokens, 0 env hits
13. [https://moveonsg.com/micro-lens-array-prototyping-production](https://moveonsg.com/micro-lens-array-prototyping-production) — `en`, 838 tokens, 0 env hits
14. [https://moveonsg.com/why-liquid-silicone-rubber-lsr-is-transforming-optical-component-manufacturing](https://moveonsg.com/why-liquid-silicone-rubber-lsr-is-transforming-optical-component-manufacturing) — `en`, 762 tokens, 4 env hits — keywords: `environmental`×4
15. [https://moveonsg.com/what-are-freeform-optics](https://moveonsg.com/what-are-freeform-optics) — `en`, 449 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 6
- `environment` × 2
- `energy` × 1
- `emitter` × 1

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
