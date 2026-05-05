# Word Count Report: https://www.ti.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,137
- **env_word_count:** 51
- **env_orientation_raw:** 0.50%

## Multi-language alternates declared by site

- `en` → [https://ti.vc/](https://ti.vc/)

## Sources cited (pages crawled)

1. [https://ti.vc/](https://ti.vc/) — `en`, 509 tokens, 1 env hits — keywords: `energy`×1
2. [https://ti.vc/esgpolicy](https://ti.vc/esgpolicy) — `en`, 877 tokens, 11 env hits — keywords: `sustainability`×6, `environmental`×4, `sustainable`×1
3. [https://ti.vc/about](https://ti.vc/about) — `en`, 458 tokens, 2 env hits — keywords: `solar`×1, `energy`×1
4. [https://ti.vc/nefarious-actors-are-trying-to-disrupt-my-business-what-do-i-do-about-it](https://ti.vc/nefarious-actors-are-trying-to-disrupt-my-business-what-do-i-do-about-it) — `en`, 1,045 tokens, 1 env hits — keywords: `environments`×1
5. [https://ti.vc/what-is-2023-telling-us-about-the-future-of-venture-capital](https://ti.vc/what-is-2023-telling-us-about-the-future-of-venture-capital) — `en`, 1,202 tokens, 7 env hits — keywords: `climate`×3, `environment`×1, `energy`×1, `sustainable`×1, `solar`×1
6. [https://ti.vc/titanium-ventures-leads-series-a-round-in-bedrock-energy-pioneering-the-next-generation-of-geothermal-solutions](https://ti.vc/titanium-ventures-leads-series-a-round-in-bedrock-energy-pioneering-the-next-generation-of-geothermal-solutions) — `en`, 650 tokens, 18 env hits — keywords: `energy`×14, `sustainable`×2, `emissions`×1, `sustainability`×1
7. [https://ti.vc/vcplatform](https://ti.vc/vcplatform) — `en`, 2,306 tokens, 6 env hits — keywords: `solar`×3, `energy`×2, `sustainable`×1
8. [https://ti.vc/titanium-ventures-invests-in-rapid-canvas-democratizing-ai-driven-business-transformation](https://ti.vc/titanium-ventures-invests-in-rapid-canvas-democratizing-ai-driven-business-transformation) — `en`, 672 tokens, 1 env hits — keywords: `environment`×1
9. [https://ti.vc/locations](https://ti.vc/locations) — `en`, 88 tokens, 0 env hits
10. [https://ti.vc/ten-minutes-with-titanium-featuring-coalesce](https://ti.vc/ten-minutes-with-titanium-featuring-coalesce) — `en`, 144 tokens, 0 env hits
11. [https://ti.vc/titanium-ventures-celebrates-data-driven-investment-success-with-fund-iii-portfolio](https://ti.vc/titanium-ventures-celebrates-data-driven-investment-success-with-fund-iii-portfolio) — `en`, 457 tokens, 0 env hits
12. [https://ti.vc/titanium-ventures-leads-bforeais-series-b-round-a-pioneer-in-predictive-attack-intelligence-and-digital-risk-protection](https://ti.vc/titanium-ventures-leads-bforeais-series-b-round-a-pioneer-in-predictive-attack-intelligence-and-digital-risk-protection) — `en`, 473 tokens, 1 env hits — keywords: `environments`×1
13. [https://ti.vc/insights](https://ti.vc/insights) — `en`, 167 tokens, 1 env hits — keywords: `energy`×1
14. [https://ti.vc/portfolio](https://ti.vc/portfolio) — `en`, 739 tokens, 1 env hits — keywords: `energy`×1
15. [https://ti.vc/press](https://ti.vc/press) — `en`, 350 tokens, 1 env hits — keywords: `climate`×1

## Env-word breakdown (matched, in original language)

- `energy` × 21
- `sustainability` × 7
- `sustainable` × 5
- `solar` × 5
- `environmental` × 4
- `climate` × 4
- `environments` × 2
- `environment` × 2
- `emissions` × 1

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
