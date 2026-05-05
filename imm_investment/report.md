# Word Count Report: https://imminvestment.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** ko (primary: `ko`)
- **translated:** 0
- **total_word_count:** 9,456
- **env_word_count:** 20
- **env_orientation_raw:** 0.21%

## Multi-language alternates declared by site

- `ko` → [https://imminvestment.com/](https://imminvestment.com/)

## Sources cited (pages crawled)

1. [https://imminvestment.com/](https://imminvestment.com/) — `en`, 113 tokens, 1 env hits — keywords: `environments`×1
2. [https://imminvestment.com/company](https://imminvestment.com/company) — `en`, 1,353 tokens, 1 env hits — keywords: `energy`×1
3. [https://imminvestment.com/value](https://imminvestment.com/value) — `en`, 1,483 tokens, 7 env hits — keywords: `sustainable`×5, `preserving`×1, `environmental`×1
4. [https://imminvestment.com/portfolio](https://imminvestment.com/portfolio) — `en`, 1,661 tokens, 8 env hits — keywords: `energy`×2, `sustainable`×2, `water`×1, `waste`×1, `recycling`×1, `solarconnect`×1
5. [https://imminvestment.com/kor](https://imminvestment.com/kor) — `ko`, 33 tokens, 0 env hits
6. [https://imminvestment.com/team](https://imminvestment.com/team) — `en`, 1,407 tokens, 1 env hits — keywords: `environments`×1
7. [https://imminvestment.com/jpn](https://imminvestment.com/jpn) — `ja`, 37 tokens, 0 env hits
8. [https://imminvestment.com/kor/company](https://imminvestment.com/kor/company) — `ko`, 585 tokens, 0 env hits
9. [https://imminvestment.com/jpn/company](https://imminvestment.com/jpn/company) — `ja`, 602 tokens, 0 env hits
10. [https://imminvestment.com/value-bak250731](https://imminvestment.com/value-bak250731) — `en`, 391 tokens, 1 env hits — keywords: `sustainable`×1
11. [https://imminvestment.com/news](https://imminvestment.com/news) — `en`, 96 tokens, 0 env hits
12. [https://imminvestment.com/recruit](https://imminvestment.com/recruit) — `en`, 40 tokens, 0 env hits
13. [https://imminvestment.com/recruit/view](https://imminvestment.com/recruit/view) — `en`, 7 tokens, 0 env hits
14. [https://imminvestment.com/kor/value](https://imminvestment.com/kor/value) — `ko`, 271 tokens, 1 env hits — keywords: `environmental`×1
15. [https://imminvestment.com/kor/team](https://imminvestment.com/kor/team) — `en`, 1,377 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 8
- `energy` × 3
- `environments` × 2
- `environmental` × 2
- `preserving` × 1
- `water` × 1
- `waste` × 1
- `recycling` × 1
- `solarconnect` × 1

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
