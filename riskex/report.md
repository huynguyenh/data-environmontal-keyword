# Word Count Report: https://www.riskex.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,291
- **env_word_count:** 20
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://riskex.com/](https://riskex.com/)

## Sources cited (pages crawled)

1. [https://riskex.com/](https://riskex.com/) — `en`, 1,111 tokens, 1 env hits — keywords: `climate`×1
2. [https://riskex.com/about-us](https://riskex.com/about-us) — `en`, 811 tokens, 2 env hits — keywords: `environment`×2
3. [https://riskex.com/littering-of-masks-causes-environmental-and-hs-hazards](https://riskex.com/littering-of-masks-causes-environmental-and-hs-hazards) — `en`, 341 tokens, 8 env hits — keywords: `environmental`×5, `contaminated`×1, `pollution`×1, `waste`×1
4. [https://riskex.com/speak-up-about-safety-issues](https://riskex.com/speak-up-about-safety-issues) — `en`, 532 tokens, 2 env hits — keywords: `natural`×1, `climate`×1
5. [https://riskex.com/3-8m-hse-fine-chemical-safety-lessons](https://riskex.com/3-8m-hse-fine-chemical-safety-lessons) — `en`, 929 tokens, 2 env hits — keywords: `contaminated`×1, `environment`×1
6. [https://riskex.com/accident-and-incident-management](https://riskex.com/accident-and-incident-management) — `en`, 678 tokens, 0 env hits
7. [https://riskex.com/customer-testimonials](https://riskex.com/customer-testimonials) — `en`, 1,109 tokens, 0 env hits
8. [https://riskex.com/safety-inspection-software](https://riskex.com/safety-inspection-software) — `en`, 586 tokens, 0 env hits
9. [https://riskex.com/7-day-free-trial](https://riskex.com/7-day-free-trial) — `en`, 490 tokens, 0 env hits
10. [https://riskex.com/partner-ecosystem](https://riskex.com/partner-ecosystem) — `en`, 1,590 tokens, 2 env hits — keywords: `sustainable`×2
11. [https://riskex.com/safety-audit-software](https://riskex.com/safety-audit-software) — `en`, 587 tokens, 0 env hits
12. [https://riskex.com/our-credentials](https://riskex.com/our-credentials) — `en`, 267 tokens, 2 env hits — keywords: `environment`×1, `natural`×1
13. [https://riskex.com/health-and-safety-newsletter](https://riskex.com/health-and-safety-newsletter) — `en`, 112 tokens, 0 env hits
14. [https://riskex.com/why-keeping-an-sds-on-file-is-not-enough](https://riskex.com/why-keeping-an-sds-on-file-is-not-enough) — `en`, 1,097 tokens, 0 env hits
15. [https://riskex.com/qr-codes-transform-workplace-health-safety-engagement](https://riskex.com/qr-codes-transform-workplace-health-safety-engagement) — `en`, 1,051 tokens, 1 env hits — keywords: `environments`×1

## Env-word breakdown (matched, in original language)

- `environmental` × 5
- `environment` × 4
- `climate` × 2
- `contaminated` × 2
- `natural` × 2
- `sustainable` × 2
- `pollution` × 1
- `waste` × 1
- `environments` × 1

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
