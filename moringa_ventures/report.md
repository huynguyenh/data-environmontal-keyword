# Word Count Report: https://moringa-ventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 5,236
- **env_word_count:** 58
- **env_orientation_raw:** 1.11%

## Sources cited (pages crawled)

1. [https://moringa-ventures.com/](https://moringa-ventures.com/) — `en`, 3,177 tokens, 50 env hits — keywords: `energy`×24, `sustainability`×8, `sustainable`×8, `environmental`×8, `environment`×2
2. [https://moringa-ventures.com/programmes](https://moringa-ventures.com/programmes) — `en`, 221 tokens, 0 env hits
3. [https://moringa-ventures.com/form](https://moringa-ventures.com/form) — `en`, 280 tokens, 0 env hits
4. [https://moringa-ventures.com/blog](https://moringa-ventures.com/blog) — `en`, 386 tokens, 2 env hits — keywords: `environment`×2
5. [https://moringa-ventures.com/network](https://moringa-ventures.com/network) — `en`, 214 tokens, 2 env hits — keywords: `sustainability`×2
6. [https://moringa-ventures.com/track-record/asmech](https://moringa-ventures.com/track-record/asmech) — `en`, 141 tokens, 0 env hits
7. [https://moringa-ventures.com/track-record/miliki-rumah](https://moringa-ventures.com/track-record/miliki-rumah) — `en`, 119 tokens, 0 env hits
8. [https://moringa-ventures.com/track-record/sensorflow](https://moringa-ventures.com/track-record/sensorflow) — `en`, 83 tokens, 4 env hits — keywords: `energy`×2, `sustainability`×2
9. [https://moringa-ventures.com/track-record/corsiva-lab](https://moringa-ventures.com/track-record/corsiva-lab) — `ca`, 69 tokens, 0 env hits
10. [https://moringa-ventures.com/track-record/intentai](https://moringa-ventures.com/track-record/intentai) — `ca`, 67 tokens, 0 env hits
11. [https://moringa-ventures.com/track-record/oosh](https://moringa-ventures.com/track-record/oosh) — `mixed`, 95 tokens, 0 env hits
12. [https://moringa-ventures.com/track-record/somin](https://moringa-ventures.com/track-record/somin) — `mixed`, 95 tokens, 0 env hits
13. [https://moringa-ventures.com/track-record/awantunai](https://moringa-ventures.com/track-record/awantunai) — `mixed`, 95 tokens, 0 env hits
14. [https://moringa-ventures.com/track-record/gozem](https://moringa-ventures.com/track-record/gozem) — `mixed`, 95 tokens, 0 env hits
15. [https://moringa-ventures.com/track-record/securitize](https://moringa-ventures.com/track-record/securitize) — `it`, 99 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 26
- `sustainability` × 12
- `sustainable` × 8
- `environmental` × 8
- `environment` × 4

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
