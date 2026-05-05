# Word Count Report: https://apventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 9,312
- **env_word_count:** 151
- **env_orientation_raw:** 1.62%

## Sources cited (pages crawled)

1. [https://apventures.com/](https://apventures.com/) — `en`, 229 tokens, 4 env hits — keywords: `energy`×2, `natural`×1, `climate`×1
2. [https://apventures.com/portfolio](https://apventures.com/portfolio) — `en`, 381 tokens, 11 env hits — keywords: `carbon`×3, `energy`×1, `recycling`×1, `environments`×1, `environmental`×1, `natural`×1, `air`×1, `waste`×1, `water`×1
3. [https://apventures.com/people](https://apventures.com/people) — `en`, 3,923 tokens, 43 env hits — keywords: `energy`×12, `sustainable`×7, `carbon`×5, `natural`×5, `climate`×4, `environment`×3, `water`×2, `sustainability`×2, `watercolour`×1, `emissions`×1, `environmental`×1
4. [https://apventures.com/get-in-touch](https://apventures.com/get-in-touch) — `en`, 34 tokens, 0 env hits
5. [https://apventures.com/news](https://apventures.com/news) — `en`, 3,815 tokens, 70 env hits — keywords: `energy`×30, `climate`×11, `carbon`×8, `air`×7, `sustainable`×3, `natural`×3, `emission`×2, `environmental`×1, `emissions`×1, `waste`×1, `energy-efficient`×1, `emission-free`×1, `preservation`×1
6. [https://apventures.com/our-focus](https://apventures.com/our-focus) — `en`, 479 tokens, 23 env hits — keywords: `energy`×8, `carbon`×7, `sustainable`×4, `emission`×1, `environment`×1, `emissions`×1, `fertilisers`×1
7. [https://apventures.com/ap-ventures-2025-event-post-event-materials](https://apventures.com/ap-ventures-2025-event-post-event-materials) — `en`, 92 tokens, 0 env hits
8. [https://apventures.com/person](https://apventures.com/person) — `en`, 200 tokens, 0 env hits
9. [https://apventures.com/person/birgit-behrendt](https://apventures.com/person/birgit-behrendt) — `en`, 23 tokens, 0 env hits
10. [https://apventures.com/person/marde-van-wyk](https://apventures.com/person/marde-van-wyk) — `en`, 25 tokens, 0 env hits
11. [https://apventures.com/person/niki-dembitz](https://apventures.com/person/niki-dembitz) — `mixed`, 19 tokens, 0 env hits
12. [https://apventures.com/person/pamela-darchiville](https://apventures.com/person/pamela-darchiville) — `en`, 23 tokens, 0 env hits
13. [https://apventures.com/person/penny-freer](https://apventures.com/person/penny-freer) — `en`, 23 tokens, 0 env hits
14. [https://apventures.com/person/risei-goto](https://apventures.com/person/risei-goto) — `en`, 23 tokens, 0 env hits
15. [https://apventures.com/person/yonatan-sher](https://apventures.com/person/yonatan-sher) — `en`, 23 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 53
- `carbon` × 23
- `climate` × 16
- `sustainable` × 14
- `natural` × 10
- `air` × 8
- `environment` × 4
- `environmental` × 3
- `water` × 3
- `emissions` × 3
- `emission` × 3
- `waste` × 2
- `sustainability` × 2
- `recycling` × 1
- `environments` × 1
- `watercolour` × 1
- `energy-efficient` × 1
- `emission-free` × 1
- `preservation` × 1
- `fertilisers` × 1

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
