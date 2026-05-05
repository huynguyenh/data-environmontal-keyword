# Word Count Report: https://www.cove.sg

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,372
- **env_word_count:** 3
- **env_orientation_raw:** 0.06%

## Multi-language alternates declared by site

- `en` → [https://cove.sg/](https://cove.sg/)

## Sources cited (pages crawled)

1. [https://cove.sg/](https://cove.sg/) — `en`, 1,327 tokens, 1 env hits — keywords: `environment`×1
2. [https://cove.sg/about](https://cove.sg/about) — `en`, 229 tokens, 0 env hits
3. [https://cove.sg/listings?tag=service-apartment](https://cove.sg/listings?tag=service-apartment) — `en`, 55 tokens, 0 env hits
4. [https://cove.sg/listings?promo=central-and-west-service-apartment&term=short](https://cove.sg/listings?promo=central-and-west-service-apartment&term=short) — `en`, 55 tokens, 0 env hits
5. [https://cove.sg/students/jcu](https://cove.sg/students/jcu) — `en`, 1,107 tokens, 0 env hits
6. [https://cove.sg/listings?tag=essec](https://cove.sg/listings?tag=essec) — `en`, 55 tokens, 0 env hits
7. [https://cove.sg/listings/1075-cove-240-master-ensuite-room-orchid-park](https://cove.sg/listings/1075-cove-240-master-ensuite-room-orchid-park) — `en`, 163 tokens, 1 env hits — keywords: `water`×1
8. [https://cove.sg/listings/1086-cove-260-standard-room-kasturina-lodge](https://cove.sg/listings/1086-cove-260-standard-room-kasturina-lodge) — `en`, 181 tokens, 0 env hits
9. [https://cove.sg/search/apartment-for-rent-orchard](https://cove.sg/search/apartment-for-rent-orchard) — `en`, 279 tokens, 0 env hits
10. [https://cove.sg/listings?tag=nus](https://cove.sg/listings?tag=nus) — `en`, 55 tokens, 0 env hits
11. [https://cove.sg/properties/cove-275](https://cove.sg/properties/cove-275) — `en`, 478 tokens, 0 env hits
12. [https://cove.sg/listings?tag=heritage](https://cove.sg/listings?tag=heritage) — `en`, 55 tokens, 0 env hits
13. [https://cove.sg/search/apartment-for-rent-pasir-panjang-kent-ridge](https://cove.sg/search/apartment-for-rent-pasir-panjang-kent-ridge) — `en`, 285 tokens, 0 env hits
14. [https://cove.sg/listings?promo=hate-sharing](https://cove.sg/listings?promo=hate-sharing) — `en`, 55 tokens, 0 env hits
15. [https://cove.sg/press](https://cove.sg/press) — `en`, 993 tokens, 1 env hits — keywords: `energy`×1

## Env-word breakdown (matched, in original language)

- `environment` × 1
- `water` × 1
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
