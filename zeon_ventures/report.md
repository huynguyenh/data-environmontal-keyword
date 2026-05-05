# Word Count Report: https://www.zeon.ventures

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,447
- **env_word_count:** 8
- **env_orientation_raw:** 0.55%

## Multi-language alternates declared by site

- `en` → [https://zeon.ventures/](https://zeon.ventures/)

## Sources cited (pages crawled)

1. [https://zeon.ventures/](https://zeon.ventures/) — `de`, 2 tokens, 0 env hits
2. [https://zeon.ventures/about](https://zeon.ventures/about) — `en`, 525 tokens, 4 env hits — keywords: `sustainable`×4
3. [https://zeon.ventures/about/yukiko-yoda](https://zeon.ventures/about/yukiko-yoda) — `en`, 65 tokens, 0 env hits
4. [https://zeon.ventures/about/taku-matsumura](https://zeon.ventures/about/taku-matsumura) — `en`, 65 tokens, 0 env hits
5. [https://zeon.ventures/about/kyosuke-inoue](https://zeon.ventures/about/kyosuke-inoue) — `en`, 65 tokens, 0 env hits
6. [https://zeon.ventures/about/gloria-chyr](https://zeon.ventures/about/gloria-chyr) — `en`, 65 tokens, 0 env hits
7. [https://zeon.ventures/about/dennis-clark](https://zeon.ventures/about/dennis-clark) — `en`, 65 tokens, 0 env hits
8. [https://zeon.ventures/about/kazuhiro-takahashi](https://zeon.ventures/about/kazuhiro-takahashi) — `en`, 65 tokens, 0 env hits
9. [https://zeon.ventures/portfolio](https://zeon.ventures/portfolio) — `mixed`, 4 tokens, 0 env hits
10. [https://zeon.ventures/collaborations](https://zeon.ventures/collaborations) — `en`, 194 tokens, 4 env hits — keywords: `sustainable`×2, `energy`×1, `carbon`×1
11. [https://zeon.ventures/collaborations/am-batteries](https://zeon.ventures/collaborations/am-batteries) — `en`, 65 tokens, 0 env hits
12. [https://zeon.ventures/collaborations/visolis](https://zeon.ventures/collaborations/visolis) — `en`, 64 tokens, 0 env hits
13. [https://zeon.ventures/collaborations/inkbit](https://zeon.ventures/collaborations/inkbit) — `en`, 64 tokens, 0 env hits
14. [https://zeon.ventures/collaborations/coming-soon](https://zeon.ventures/collaborations/coming-soon) — `en`, 74 tokens, 0 env hits
15. [https://zeon.ventures/collaborations/syzygy-plasmonics](https://zeon.ventures/collaborations/syzygy-plasmonics) — `en`, 65 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 6
- `energy` × 1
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
