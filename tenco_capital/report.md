# Word Count Report: https://tencocapital.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,323
- **env_word_count:** 5
- **env_orientation_raw:** 0.22%

## Multi-language alternates declared by site

- `en` → [https://tencocapital.com/](https://tencocapital.com/)

## Sources cited (pages crawled)

1. [https://tencocapital.com/](https://tencocapital.com/) — `en`, 328 tokens, 0 env hits
2. [https://tencocapital.com/about](https://tencocapital.com/about) — `en`, 239 tokens, 0 env hits
3. [https://tencocapital.com/news](https://tencocapital.com/news) — `en`, 419 tokens, 1 env hits — keywords: `energy`×1
4. [https://tencocapital.com/news/industry-experts-back-invested-ph-pre-series-a-round-to-finance-education-for-thousands-of-pandemic-affected-youth](https://tencocapital.com/news/industry-experts-back-invested-ph-pre-series-a-round-to-finance-education-for-thousands-of-pandemic-affected-youth) — `en`, 160 tokens, 0 env hits
5. [https://tencocapital.com/news/cocotel](https://tencocapital.com/news/cocotel) — `en`, 117 tokens, 1 env hits — keywords: `air`×1
6. [https://tencocapital.com/news/%e2%82%b1130-million-of-funding-raised-from-educ4all-alliance-this-2022](https://tencocapital.com/news/%e2%82%b1130-million-of-funding-raised-from-educ4all-alliance-this-2022) — `en`, 169 tokens, 1 env hits — keywords: `climate`×1
7. [https://tencocapital.com/news/portfolio-spotlight-cocotel](https://tencocapital.com/news/portfolio-spotlight-cocotel) — `en`, 71 tokens, 0 env hits
8. [https://tencocapital.com/news/most-visionary-facilitymanagement-company-2023](https://tencocapital.com/news/most-visionary-facilitymanagement-company-2023) — `en`, 102 tokens, 1 env hits — keywords: `energy`×1
9. [https://tencocapital.com/news/tech-startup-pushes-blockchain-based-digital-signatures](https://tencocapital.com/news/tech-startup-pushes-blockchain-based-digital-signatures) — `en`, 114 tokens, 0 env hits
10. [https://tencocapital.com/news/innovative-digital-signature-startup-twala-partners-with-ph-senate-for-process-digitalization](https://tencocapital.com/news/innovative-digital-signature-startup-twala-partners-with-ph-senate-for-process-digitalization) — `en`, 191 tokens, 0 env hits
11. [https://tencocapital.com/news/twala-and-philippine-supreme-court-collaborate-to-establish-legal-framework-for-electronic-notarization](https://tencocapital.com/news/twala-and-philippine-supreme-court-collaborate-to-establish-legal-framework-for-electronic-notarization) — `en`, 134 tokens, 0 env hits
12. [https://tencocapital.com/news/portfolio-spotlight-ulisse-accelerating-asia](https://tencocapital.com/news/portfolio-spotlight-ulisse-accelerating-asia) — `en`, 107 tokens, 1 env hits — keywords: `environment`×1
13. [https://tencocapital.com/news/kindred-launches-first-hybrid-womens-health-clinic-in-the-philippines-esquiremag-ph](https://tencocapital.com/news/kindred-launches-first-hybrid-womens-health-clinic-in-the-philippines-esquiremag-ph) — `en`, 172 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `air` × 1
- `climate` × 1
- `environment` × 1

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
