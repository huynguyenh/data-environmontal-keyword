# Word Count Report: https://denis.com/index.php/investment

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,076
- **env_word_count:** 69
- **env_orientation_raw:** 0.76%

## Multi-language alternates declared by site

- `en` → [https://denis.com/index.php/investment](https://denis.com/index.php/investment)

## Sources cited (pages crawled)

1. [https://denis.com/index.php/investment](https://denis.com/index.php/investment) — `en`, 323 tokens, 2 env hits — keywords: `waste`×2
2. [https://denis.com/index.php/esg-report](https://denis.com/index.php/esg-report) — `en`, 91 tokens, 0 env hits
3. [https://denis.com/images/MAISON-ESG/Publication-9/Denis-ESG-Report-2025.fxl.epub](https://denis.com/images/MAISON-ESG/Publication-9/Denis-ESG-Report-2025.fxl.epub) — `?`, 0 tokens, 0 env hits
4. [https://denis.com/index.php](https://denis.com/index.php) — `en`, 553 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×2
5. [https://denis.com/index.php/inspiring](https://denis.com/index.php/inspiring) — `en`, 852 tokens, 40 env hits — keywords: `sustainable`×10, `carbon`×8, `energy`×8, `recyclability`×6, `environment`×4, `sustainability`×2, `solar`×2
6. [https://denis.com/index.php/we-answer-you](https://denis.com/index.php/we-answer-you) — `en`, 545 tokens, 0 env hits
7. [https://denis.com/index.php/food-beverages](https://denis.com/index.php/food-beverages) — `en`, 861 tokens, 2 env hits — keywords: `natural`×2
8. [https://denis.com/index.php/our-people](https://denis.com/index.php/our-people) — `?`, 0 tokens, 0 env hits
9. [https://denis.com/index.php/consumer-goods](https://denis.com/index.php/consumer-goods) — `en`, 363 tokens, 2 env hits — keywords: `air`×2
10. [https://denis.com/health-sciences](https://denis.com/health-sciences) — `en`, 611 tokens, 0 env hits
11. [https://denis.com/index.php/milestones](https://denis.com/index.php/milestones) — `en`, 2,632 tokens, 13 env hits — keywords: `carbon`×4, `waters`×2, `sustainable`×2, `recyclability`×2, `recyclable`×2, `water`×1
12. [https://denis.com/index.php/health-sciences](https://denis.com/index.php/health-sciences) — `en`, 611 tokens, 0 env hits
13. [https://denis.com/](https://denis.com/) — `en`, 553 tokens, 4 env hits — keywords: `sustainable`×2, `sustainability`×2
14. [https://denis.com/index.php/health-sciences-ai-cloud-based-medical-solutions](https://denis.com/index.php/health-sciences-ai-cloud-based-medical-solutions) — `en`, 660 tokens, 0 env hits
15. [https://denis.com/index.php/consumer-goods-la-reunion](https://denis.com/index.php/consumer-goods-la-reunion) — `en`, 421 tokens, 2 env hits — keywords: `air`×2

## Env-word breakdown (matched, in original language)

- `sustainable` × 16
- `carbon` × 12
- `energy` × 8
- `recyclability` × 8
- `sustainability` × 6
- `environment` × 4
- `air` × 4
- `waste` × 2
- `solar` × 2
- `natural` × 2
- `waters` × 2
- `recyclable` × 2
- `water` × 1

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
