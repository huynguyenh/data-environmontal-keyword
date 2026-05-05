# Word Count Report: https://www.continuumgbl.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,748
- **env_word_count:** 6
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://continuumgbl.com/](https://continuumgbl.com/)

## Sources cited (pages crawled)

1. [https://continuumgbl.com/](https://continuumgbl.com/) — `en`, 298 tokens, 0 env hits
2. [https://continuumgbl.com/about-us](https://continuumgbl.com/about-us) — `en`, 407 tokens, 0 env hits
3. [https://continuumgbl.com/about](https://continuumgbl.com/about) — `en`, 407 tokens, 0 env hits
4. [https://continuumgbl.com/services](https://continuumgbl.com/services) — `en`, 566 tokens, 0 env hits
5. [https://continuumgbl.com/skill-mentor](https://continuumgbl.com/skill-mentor) — `en`, 148 tokens, 0 env hits
6. [https://continuumgbl.com/quality-insights-360](https://continuumgbl.com/quality-insights-360) — `en`, 149 tokens, 0 env hits
7. [https://continuumgbl.com/interactiveai](https://continuumgbl.com/interactiveai) — `en`, 148 tokens, 0 env hits
8. [https://continuumgbl.com/news](https://continuumgbl.com/news) — `en`, 289 tokens, 0 env hits
9. [https://continuumgbl.com/innovations](https://continuumgbl.com/innovations) — `en`, 188 tokens, 0 env hits
10. [https://continuumgbl.com/response-genius](https://continuumgbl.com/response-genius) — `en`, 160 tokens, 0 env hits
11. [https://continuumgbl.com/fraud-defender](https://continuumgbl.com/fraud-defender) — `en`, 165 tokens, 1 env hits — keywords: `preservation`×1
12. [https://continuumgbl.com/support-navigator](https://continuumgbl.com/support-navigator) — `en`, 140 tokens, 0 env hits
13. [https://continuumgbl.com/6-reasons-why-outsourcing-customer-service-is-right-for-your-business](https://continuumgbl.com/6-reasons-why-outsourcing-customer-service-is-right-for-your-business) — `en`, 563 tokens, 1 env hits — keywords: `environment`×1
14. [https://continuumgbl.com/the-importance-of-high-quality-customer-service](https://continuumgbl.com/the-importance-of-high-quality-customer-service) — `en`, 552 tokens, 1 env hits — keywords: `environment`×1
15. [https://continuumgbl.com/how-we-set-agents-up-for-success-with-technology-training](https://continuumgbl.com/how-we-set-agents-up-for-success-with-technology-training) — `en`, 568 tokens, 3 env hits — keywords: `environment`×3

## Env-word breakdown (matched, in original language)

- `environment` × 5
- `preservation` × 1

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
