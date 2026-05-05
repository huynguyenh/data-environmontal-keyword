# Word Count Report: https://www.graphenevc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, pt (primary: `en`)
- **translated:** 0
- **total_word_count:** 14,235
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://graphenevc.com/](https://graphenevc.com/)
- `pt` → [https://graphenevc.com/br/](https://graphenevc.com/br/)

## Sources cited (pages crawled)

1. [https://graphenevc.com/](https://graphenevc.com/) — `en`, 1,333 tokens, 0 env hits
2. [https://graphenevc.com/about-us](https://graphenevc.com/about-us) — `en`, 1,203 tokens, 0 env hits
3. [https://graphenevc.com/br/about-us](https://graphenevc.com/br/about-us) — `pt`, 1,348 tokens, 0 env hits
4. [https://graphenevc.com/team](https://graphenevc.com/team) — `en`, 143 tokens, 0 env hits
5. [https://graphenevc.com/tools](https://graphenevc.com/tools) — `en`, 218 tokens, 0 env hits
6. [https://graphenevc.com/investors](https://graphenevc.com/investors) — `en`, 1,750 tokens, 0 env hits
7. [https://graphenevc.com/blog](https://graphenevc.com/blog) — `en`, 269 tokens, 0 env hits
8. [https://graphenevc.com/founders](https://graphenevc.com/founders) — `en`, 1,746 tokens, 0 env hits
9. [https://graphenevc.com/portfolio](https://graphenevc.com/portfolio) — `en`, 249 tokens, 0 env hits
10. [https://graphenevc.com/br](https://graphenevc.com/br) — `pt`, 1,425 tokens, 0 env hits
11. [https://graphenevc.com/br/investors](https://graphenevc.com/br/investors) — `pt`, 1,970 tokens, 0 env hits
12. [https://graphenevc.com/br/founders](https://graphenevc.com/br/founders) — `pt`, 1,882 tokens, 0 env hits
13. [https://graphenevc.com/br/portfolio](https://graphenevc.com/br/portfolio) — `pt`, 310 tokens, 0 env hits
14. [https://graphenevc.com/br/tools](https://graphenevc.com/br/tools) — `pt`, 244 tokens, 0 env hits
15. [https://graphenevc.com/br/team](https://graphenevc.com/br/team) — `en`, 145 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

_No environmental keywords detected._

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
