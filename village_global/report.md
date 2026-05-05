# Word Count Report: https://www.villageglobal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,175
- **env_word_count:** 9
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en` → [https://villageglobal.com/](https://villageglobal.com/)

## Sources cited (pages crawled)

1. [https://villageglobal.com/](https://villageglobal.com/) — `en`, 1,792 tokens, 1 env hits — keywords: `recharge`×1
2. [https://villageglobal.com/investing](https://villageglobal.com/investing) — `en`, 748 tokens, 0 env hits
3. [https://villageglobal.com/velocity/village-velocity-x-wes-mckinney](https://villageglobal.com/velocity/village-velocity-x-wes-mckinney) — `en`, 1,202 tokens, 1 env hits — keywords: `carbon`×1
4. [https://villageglobal.com/brand](https://villageglobal.com/brand) — `en`, 113 tokens, 0 env hits
5. [https://villageglobal.com/code-of-conduct](https://villageglobal.com/code-of-conduct) — `en`, 502 tokens, 2 env hits — keywords: `environment`×2
6. [https://villageglobal.com/network](https://villageglobal.com/network) — `en`, 511 tokens, 1 env hits — keywords: `carbon`×1
7. [https://villageglobal.com/portfolio](https://villageglobal.com/portfolio) — `en`, 1,583 tokens, 4 env hits — keywords: `air`×1, `natural`×1, `environments`×1, `climate`×1
8. [https://villageglobal.com/insights](https://villageglobal.com/insights) — `en`, 199 tokens, 0 env hits
9. [https://villageglobal.com/team](https://villageglobal.com/team) — `en`, 631 tokens, 0 env hits
10. [https://villageglobal.com/events](https://villageglobal.com/events) — `en`, 948 tokens, 0 env hits
11. [https://villageglobal.com/photo-attribution](https://villageglobal.com/photo-attribution) — `en`, 162 tokens, 0 env hits
12. [https://villageglobal.com/submit-startup](https://villageglobal.com/submit-startup) — `en`, 46 tokens, 0 env hits
13. [https://villageglobal.com/nexus](https://villageglobal.com/nexus) — `en`, 67 tokens, 0 env hits
14. [https://villageglobal.com/disclosures](https://villageglobal.com/disclosures) — `en`, 303 tokens, 0 env hits
15. [https://villageglobal.com/companies/opencover](https://villageglobal.com/companies/opencover) — `en`, 368 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 2
- `environment` × 2
- `recharge` × 1
- `air` × 1
- `natural` × 1
- `environments` × 1
- `climate` × 1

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
