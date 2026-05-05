# Word Count Report: https://she1k.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 7,865
- **env_word_count:** 21
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://she1k.com/](https://she1k.com/)

## Sources cited (pages crawled)

1. [https://she1k.com/](https://she1k.com/) — `en`, 593 tokens, 3 env hits — keywords: `sustainability`×3
2. [https://she1k.com/membership](https://she1k.com/membership) — `en`, 5 tokens, 0 env hits
3. [https://she1k.com/fomo](https://she1k.com/fomo) — `en`, 34 tokens, 0 env hits
4. [https://she1k.com/womenchangemakers](https://she1k.com/womenchangemakers) — `en`, 650 tokens, 0 env hits
5. [https://she1k.com/events](https://she1k.com/events) — `en`, 205 tokens, 0 env hits
6. [https://she1k.com/media](https://she1k.com/media) — `en`, 405 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://she1k.com/csharktank](https://she1k.com/csharktank) — `en`, 1,336 tokens, 0 env hits
8. [https://she1k.com/partner](https://she1k.com/partner) — `en`, 334 tokens, 0 env hits
9. [https://she1k.com/chiefx](https://she1k.com/chiefx) — `en`, 1,206 tokens, 1 env hits — keywords: `sustainable`×1
10. [https://she1k.com/portfolio](https://she1k.com/portfolio) — `en`, 744 tokens, 14 env hits — keywords: `sustainable`×3, `waste`×3, `carbon`×2, `emissions`×1, `environment`×1, `natural`×1, `fertilisers`×1, `emission`×1, `eco-friendly`×1
11. [https://she1k.com/pitch](https://she1k.com/pitch) — `en`, 263 tokens, 0 env hits
12. [https://she1k.com/chiefX](https://she1k.com/chiefX) — `en`, 1,206 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://she1k.com/inspiration](https://she1k.com/inspiration) — `en`, 661 tokens, 1 env hits — keywords: `natural`×1
14. [https://she1k.com/events/womenchangemakers](https://she1k.com/events/womenchangemakers) — `nl`, 36 tokens, 0 env hits
15. [https://she1k.com/corpangels](https://she1k.com/corpangels) — `en`, 187 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 5
- `sustainability` × 4
- `waste` × 3
- `carbon` × 2
- `natural` × 2
- `emissions` × 1
- `environment` × 1
- `fertilisers` × 1
- `emission` × 1
- `eco-friendly` × 1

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
