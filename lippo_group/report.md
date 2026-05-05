# Word Count Report: https://www.lippogroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,191
- **env_word_count:** 4
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://lippogroup.com/](https://lippogroup.com/)

## Sources cited (pages crawled)

1. [https://lippogroup.com/](https://lippogroup.com/) — `en`, 579 tokens, 0 env hits
2. [https://lippogroup.com/about-lippo-group](https://lippogroup.com/about-lippo-group) — `en`, 217 tokens, 0 env hits
3. [https://lippogroup.com/businesses/financial-services](https://lippogroup.com/businesses/financial-services) — `en`, 164 tokens, 0 env hits
4. [https://lippogroup.com/businesses/telcom-multimedia](https://lippogroup.com/businesses/telcom-multimedia) — `en`, 166 tokens, 0 env hits
5. [https://lippogroup.com/businesses/retail](https://lippogroup.com/businesses/retail) — `en`, 104 tokens, 0 env hits
6. [https://lippogroup.com/businesses/media-news](https://lippogroup.com/businesses/media-news) — `en`, 123 tokens, 0 env hits
7. [https://lippogroup.com/mochtar-riady](https://lippogroup.com/mochtar-riady) — `en`, 193 tokens, 0 env hits
8. [https://lippogroup.com/businesses/hospitality-leisure](https://lippogroup.com/businesses/hospitality-leisure) — `?`, 0 tokens, 0 env hits
9. [https://lippogroup.com/businesses/digital-technologies](https://lippogroup.com/businesses/digital-technologies) — `en`, 217 tokens, 0 env hits
10. [https://lippogroup.com/stewardship](https://lippogroup.com/stewardship) — `en`, 322 tokens, 0 env hits
11. [https://lippogroup.com/businesses](https://lippogroup.com/businesses) — `en`, 188 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
12. [https://lippogroup.com/businesses/aryaduta-hotels](https://lippogroup.com/businesses/aryaduta-hotels) — `en`, 112 tokens, 0 env hits
13. [https://lippogroup.com/businesses/real-estate](https://lippogroup.com/businesses/real-estate) — `en`, 188 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
14. [https://lippogroup.com/businesses/healthcare](https://lippogroup.com/businesses/healthcare) — `en`, 193 tokens, 0 env hits
15. [https://lippogroup.com/media](https://lippogroup.com/media) — `en`, 425 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 2
- `environments` × 2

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
