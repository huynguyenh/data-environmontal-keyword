# Word Count Report: https://www.quona.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 9,955
- **env_word_count:** 88
- **env_orientation_raw:** 0.88%

## Multi-language alternates declared by site

- `en` → [https://quona.com/](https://quona.com/)

## Sources cited (pages crawled)

1. [https://quona.com/](https://quona.com/) — `en`, 405 tokens, 0 env hits
2. [https://quona.com/impact](https://quona.com/impact) — `en`, 2,221 tokens, 6 env hits — keywords: `sustainable`×5, `energy`×1
3. [https://quona.com/can-we-measure-impact-in-impact-investing](https://quona.com/can-we-measure-impact-in-impact-investing) — `en`, 16 tokens, 0 env hits
4. [https://quona.com/quona-selected-for-impact-assets-50-honor](https://quona.com/quona-selected-for-impact-assets-50-honor) — `en`, 12 tokens, 0 env hits
5. [https://quona.com/our-story](https://quona.com/our-story) — `en`, 564 tokens, 1 env hits — keywords: `climate`×1
6. [https://quona.com/blog](https://quona.com/blog) — `en`, 1,028 tokens, 3 env hits — keywords: `solar`×1, `energy`×1, `environment`×1
7. [https://quona.com/disclosures](https://quona.com/disclosures) — `en`, 1,931 tokens, 78 env hits — keywords: `sustainability`×47, `sustainable`×20, `environmental`×6, `emissions`×1, `water`×1, `waste`×1, `carbon`×1, `climate`×1
8. [https://quona.com/team](https://quona.com/team) — `en`, 168 tokens, 0 env hits
9. [https://quona.com/events](https://quona.com/events) — `en`, 223 tokens, 0 env hits
10. [https://quona.com/portfolio](https://quona.com/portfolio) — `en`, 3,261 tokens, 0 env hits
11. [https://quona.com/a-23-year-old-b2b-company-has-shown-how-keen-india-is-for-tech-ipos](https://quona.com/a-23-year-old-b2b-company-has-shown-how-keen-india-is-for-tech-ipos) — `en`, 28 tokens, 0 env hits
12. [https://quona.com/quona-leads-aryas-21m-series-b-to-provide-farmers-in-india-finance-and-post-harvest-services](https://quona.com/quona-leads-aryas-21m-series-b-to-provide-farmers-in-india-finance-and-post-harvest-services) — `en`, 16 tokens, 0 env hits
13. [https://quona.com/wsj-quona-capital-raises-203-million-fund-for-fintech-in-emerging-markets](https://quona.com/wsj-quona-capital-raises-203-million-fund-for-fintech-in-emerging-markets) — `en`, 26 tokens, 0 env hits
14. [https://quona.com/south-african-sme-finance-startup-lulalend-raises-6-5m-series-a](https://quona.com/south-african-sme-finance-startup-lulalend-raises-6-5m-series-a) — `en`, 24 tokens, 0 env hits
15. [https://quona.com/sunday-the-southeast-asian-insurtech-raises-usd-11-million-series-a2-led-by-quona-capital](https://quona.com/sunday-the-southeast-asian-insurtech-raises-usd-11-million-series-a2-led-by-quona-capital) — `en`, 32 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 47
- `sustainable` × 25
- `environmental` × 6
- `energy` × 2
- `climate` × 2
- `solar` × 1
- `environment` × 1
- `emissions` × 1
- `water` × 1
- `waste` × 1
- `carbon` × 1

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
