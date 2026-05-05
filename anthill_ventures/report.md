# Word Count Report: https://anthillventures.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 5,382
- **env_word_count:** 36
- **env_orientation_raw:** 0.67%

## Multi-language alternates declared by site

- `en` → [https://anthillventures.com/](https://anthillventures.com/)

## Sources cited (pages crawled)

1. [https://anthillventures.com/](https://anthillventures.com/) — `en`, 656 tokens, 8 env hits — keywords: `climate`×5, `energy`×1, `sustainable`×1, `sustainability`×1
2. [https://anthillventures.com/about](https://anthillventures.com/about) — `en`, 566 tokens, 4 env hits — keywords: `climate`×2, `sustainable`×2
3. [https://anthillventures.com/speedscalers](https://anthillventures.com/speedscalers) — `en`, 471 tokens, 2 env hits — keywords: `air`×1, `sustainability`×1
4. [https://anthillventures.com/insights](https://anthillventures.com/insights) — `en`, 188 tokens, 4 env hits — keywords: `climate`×3, `sustainability`×1
5. [https://anthillventures.com/programs](https://anthillventures.com/programs) — `en`, 679 tokens, 6 env hits — keywords: `climate`×3, `energy`×1, `waste`×1, `water`×1
6. [https://anthillventures.com/stories](https://anthillventures.com/stories) — `en`, 194 tokens, 0 env hits
7. [https://anthillventures.com/team](https://anthillventures.com/team) — `en`, 430 tokens, 4 env hits — keywords: `sustainable`×2, `climate`×1, `sustainability`×1
8. [https://anthillventures.com/portfolio](https://anthillventures.com/portfolio) — `en`, 169 tokens, 1 env hits — keywords: `climate`×1
9. [https://anthillventures.com/philosophy](https://anthillventures.com/philosophy) — `en`, 546 tokens, 5 env hits — keywords: `sustainable`×3, `climate`×1, `sustainability`×1
10. [https://anthillventures.com/info/styleguide](https://anthillventures.com/info/styleguide) — `en`, 644 tokens, 0 env hits
11. [https://anthillventures.com/info/license](https://anthillventures.com/info/license) — `en`, 127 tokens, 0 env hits
12. [https://anthillventures.com/info/changelog](https://anthillventures.com/info/changelog) — `en`, 7 tokens, 0 env hits
13. [https://anthillventures.com/mentors/aditya-ghosh](https://anthillventures.com/mentors/aditya-ghosh) — `en`, 183 tokens, 2 env hits — keywords: `air`×2
14. [https://anthillventures.com/mentors/ajai-kumar](https://anthillventures.com/mentors/ajai-kumar) — `en`, 189 tokens, 0 env hits
15. [https://anthillventures.com/mentors/amit-mehta](https://anthillventures.com/mentors/amit-mehta) — `en`, 333 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 16
- `sustainable` × 8
- `sustainability` × 5
- `air` × 3
- `energy` × 2
- `waste` × 1
- `water` × 1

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
