# Word Count Report: https://zero-errorsystems.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,760
- **env_word_count:** 25
- **env_orientation_raw:** 0.29%

## Multi-language alternates declared by site

- `en` → [https://zero-errorsystems.com/](https://zero-errorsystems.com/)

## Sources cited (pages crawled)

1. [https://zero-errorsystems.com/](https://zero-errorsystems.com/) — `en`, 227 tokens, 6 env hits — keywords: `solar`×3, `sustainable`×1, `environments`×1, `preservation`×1
2. [https://zero-errorsystems.com/about](https://zero-errorsystems.com/about) — `en`, 1,708 tokens, 4 env hits — keywords: `environment`×2, `sustainability`×1, `sustainable`×1
3. [https://zero-errorsystems.com/about-us](https://zero-errorsystems.com/about-us) — `en`, 1,708 tokens, 4 env hits — keywords: `environment`×2, `sustainability`×1, `sustainable`×1
4. [https://zero-errorsystems.com/a-single-microelectronic-glitch-can-jeopardize-an-entire-space-mission](https://zero-errorsystems.com/a-single-microelectronic-glitch-can-jeopardize-an-entire-space-mission) — `en`, 75 tokens, 0 env hits
5. [https://zero-errorsystems.com/products/laser-diagnostic-test](https://zero-errorsystems.com/products/laser-diagnostic-test) — `en`, 140 tokens, 0 env hits
6. [https://zero-errorsystems.com/products/zsomtm-m01-microprocessor](https://zero-errorsystems.com/products/zsomtm-m01-microprocessor) — `en`, 417 tokens, 3 env hits — keywords: `environments`×2, `environment`×1
7. [https://zero-errorsystems.com/products/zs-vf01-zedac-module-voterframs](https://zero-errorsystems.com/products/zs-vf01-zedac-module-voterframs) — `en`, 710 tokens, 0 env hits
8. [https://zero-errorsystems.com/products/dcdc-converter](https://zero-errorsystems.com/products/dcdc-converter) — `en`, 848 tokens, 0 env hits
9. [https://zero-errorsystems.com/products/radiation-tolerant-system-on-module-zynqtm-ultrascaletm-mpsoc-fpga-zsom-f01](https://zero-errorsystems.com/products/radiation-tolerant-system-on-module-zynqtm-ultrascaletm-mpsoc-fpga-zsom-f01) — `en`, 494 tokens, 0 env hits
10. [https://zero-errorsystems.com/products/rhbd](https://zero-errorsystems.com/products/rhbd) — `en`, 187 tokens, 0 env hits
11. [https://zero-errorsystems.com/zero-error-systems-zes-pte-ltd-awarded-best-space-electronics-manufacturing-company-2026-asia](https://zero-errorsystems.com/zero-error-systems-zes-pte-ltd-awarded-best-space-electronics-manufacturing-company-2026-asia) — `en`, 415 tokens, 3 env hits — keywords: `sustainable`×2, `environments`×1
12. [https://zero-errorsystems.com/products/pol](https://zero-errorsystems.com/products/pol) — `en`, 475 tokens, 2 env hits — keywords: `environments`×2
13. [https://zero-errorsystems.com/products/ldap](https://zero-errorsystems.com/products/ldap) — `en`, 416 tokens, 0 env hits
14. [https://zero-errorsystems.com/products/lcl-latching-current-limiter](https://zero-errorsystems.com/products/lcl-latching-current-limiter) — `en`, 541 tokens, 0 env hits
15. [https://zero-errorsystems.com/products/voter](https://zero-errorsystems.com/products/voter) — `en`, 399 tokens, 3 env hits — keywords: `environments`×2, `energy`×1

## Env-word breakdown (matched, in original language)

- `environments` × 8
- `sustainable` × 5
- `environment` × 5
- `solar` × 3
- `sustainability` × 2
- `preservation` × 1
- `energy` × 1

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
