# Word Count Report: https://www.dwfritz.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 15,132
- **env_word_count:** 49
- **env_orientation_raw:** 0.32%

## Multi-language alternates declared by site

- `en` → [https://dwfritz.com/](https://dwfritz.com/)

## Sources cited (pages crawled)

1. [https://dwfritz.com/](https://dwfritz.com/) — `en`, 1,150 tokens, 3 env hits — keywords: `energy`×3
2. [https://dwfritz.com/about](https://dwfritz.com/about) — `en`, 1,026 tokens, 0 env hits
3. [https://dwfritz.com/about/legacy](https://dwfritz.com/about/legacy) — `en`, 1,052 tokens, 4 env hits — keywords: `energy`×3, `environment`×1
4. [https://dwfritz.com/industries/automation-in-automotive-electric-vehicle-manufacturing](https://dwfritz.com/industries/automation-in-automotive-electric-vehicle-manufacturing) — `en`, 823 tokens, 0 env hits
5. [https://dwfritz.com/products/amp-3100](https://dwfritz.com/products/amp-3100) — `en`, 858 tokens, 1 env hits — keywords: `air`×1
6. [https://dwfritz.com/precision-automation/solutions/custom-sensor-lighting](https://dwfritz.com/precision-automation/solutions/custom-sensor-lighting) — `en`, 942 tokens, 1 env hits — keywords: `energy`×1
7. [https://dwfritz.com/industries/automation-in-life-sciences-medical-device-manufacturing](https://dwfritz.com/industries/automation-in-life-sciences-medical-device-manufacturing) — `en`, 980 tokens, 5 env hits — keywords: `environments`×4, `waste`×1
8. [https://dwfritz.com/products/defect-detection-system](https://dwfritz.com/products/defect-detection-system) — `en`, 884 tokens, 3 env hits — keywords: `natural`×1, `waste`×1, `air`×1
9. [https://dwfritz.com/precision-automation/solutions/software-solutions](https://dwfritz.com/precision-automation/solutions/software-solutions) — `en`, 918 tokens, 1 env hits — keywords: `energy`×1
10. [https://dwfritz.com/industries/automation-in-aerospace-manufacturing](https://dwfritz.com/industries/automation-in-aerospace-manufacturing) — `en`, 1,034 tokens, 0 env hits
11. [https://dwfritz.com/industries/automation-in-energy-storage-and-battery-manufacturing](https://dwfritz.com/industries/automation-in-energy-storage-and-battery-manufacturing) — `en`, 875 tokens, 15 env hits — keywords: `energy`×14, `solar`×1
12. [https://dwfritz.com/precision-automation/solutions/precision-material-handling](https://dwfritz.com/precision-automation/solutions/precision-material-handling) — `en`, 921 tokens, 3 env hits — keywords: `environments`×2, `energy`×1
13. [https://dwfritz.com/support-and-service](https://dwfritz.com/support-and-service) — `en`, 808 tokens, 0 env hits
14. [https://dwfritz.com/precision-automation/solutions](https://dwfritz.com/precision-automation/solutions) — `en`, 2,861 tokens, 13 env hits — keywords: `environments`×10, `energy`×3
15. [https://dwfritz.com/products](https://dwfritz.com/products) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 26
- `environments` × 16
- `air` × 2
- `waste` × 2
- `environment` × 1
- `natural` × 1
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
