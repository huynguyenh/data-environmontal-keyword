# Word Count Report: https://venturegarage.in

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,412
- **env_word_count:** 16
- **env_orientation_raw:** 0.30%

## Multi-language alternates declared by site

- `en` → [https://venturegarage.in/](https://venturegarage.in/)

## Sources cited (pages crawled)

1. [https://venturegarage.in/](https://venturegarage.in/) — `en`, 337 tokens, 0 env hits
2. [https://venturegarage.in/about-us](https://venturegarage.in/about-us) — `en`, 248 tokens, 0 env hits
3. [https://venturegarage.in/event/all-about-fund-raise](https://venturegarage.in/event/all-about-fund-raise) — `?`, 0 tokens, 0 env hits
4. [https://venturegarage.in/featured-startups](https://venturegarage.in/featured-startups) — `en`, 349 tokens, 0 env hits
5. [https://venturegarage.in/2022/12](https://venturegarage.in/2022/12) — `en`, 244 tokens, 0 env hits
6. [https://venturegarage.in/2019/08](https://venturegarage.in/2019/08) — `en`, 225 tokens, 0 env hits
7. [https://venturegarage.in/feed](https://venturegarage.in/feed) — `?`, 0 tokens, 0 env hits
8. [https://venturegarage.in/2017/10](https://venturegarage.in/2017/10) — `en`, 612 tokens, 2 env hits — keywords: `sustainable`×1, `environments`×1
9. [https://venturegarage.in//startups](https://venturegarage.in//startups) — `en`, 595 tokens, 0 env hits
10. [https://venturegarage.in/2025/06](https://venturegarage.in/2025/06) — `en`, 771 tokens, 0 env hits
11. [https://venturegarage.in/2023/02](https://venturegarage.in/2023/02) — `en`, 197 tokens, 0 env hits
12. [https://venturegarage.in/2022/01](https://venturegarage.in/2022/01) — `en`, 824 tokens, 0 env hits
13. [https://venturegarage.in/2021/05](https://venturegarage.in/2021/05) — `en`, 294 tokens, 0 env hits
14. [https://venturegarage.in/2020/08](https://venturegarage.in/2020/08) — `en`, 243 tokens, 0 env hits
15. [https://venturegarage.in/infrax](https://venturegarage.in/infrax) — `en`, 473 tokens, 14 env hits — keywords: `solar`×10, `energy`×3, `carbon`×1

## Env-word breakdown (matched, in original language)

- `solar` × 10
- `energy` × 3
- `sustainable` × 1
- `environments` × 1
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
