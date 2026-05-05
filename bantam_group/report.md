# Word Count Report: https://www.bantamgroup.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 8,681
- **env_word_count:** 8
- **env_orientation_raw:** 0.09%

## Multi-language alternates declared by site

- `en` → [https://bantamgroup.com/](https://bantamgroup.com/)

## Sources cited (pages crawled)

1. [https://bantamgroup.com/](https://bantamgroup.com/) — `en`, 994 tokens, 0 env hits
2. [https://bantamgroup.com/about-us/affiliations](https://bantamgroup.com/about-us/affiliations) — `en`, 298 tokens, 0 env hits
3. [https://bantamgroup.com/about-us/grandvizier](https://bantamgroup.com/about-us/grandvizier) — `en`, 562 tokens, 0 env hits
4. [https://bantamgroup.com/about-us/bio](https://bantamgroup.com/about-us/bio) — `en`, 368 tokens, 0 env hits
5. [https://bantamgroup.com/about-us](https://bantamgroup.com/about-us) — `en`, 353 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
6. [https://bantamgroup.com/about](https://bantamgroup.com/about) — `en`, 700 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
7. [https://bantamgroup.com/what-we-do](https://bantamgroup.com/what-we-do) — `en`, 564 tokens, 0 env hits
8. [https://bantamgroup.com/about/affiliations/index.html](https://bantamgroup.com/about/affiliations/index.html) — `?`, 0 tokens, 0 env hits
9. [https://bantamgroup.com/work-with-us](https://bantamgroup.com/work-with-us) — `en`, 243 tokens, 0 env hits
10. [https://bantamgroup.com/bantam-group](https://bantamgroup.com/bantam-group) — `en`, 354 tokens, 2 env hits — keywords: `natural`×1, `energy`×1
11. [https://bantamgroup.com/grandvizier](https://bantamgroup.com/grandvizier) — `en`, 562 tokens, 0 env hits
12. [https://bantamgroup.com/portfolio](https://bantamgroup.com/portfolio) — `en`, 584 tokens, 1 env hits — keywords: `water`×1
13. [https://bantamgroup.com/news](https://bantamgroup.com/news) — `en`, 2,407 tokens, 1 env hits — keywords: `emits`×1
14. [https://bantamgroup.com/joe-caruso](https://bantamgroup.com/joe-caruso) — `en`, 386 tokens, 0 env hits
15. [https://bantamgroup.com/2017/08/25/cake](https://bantamgroup.com/2017/08/25/cake) — `en`, 306 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `natural` × 3
- `energy` × 3
- `water` × 1
- `emits` × 1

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
