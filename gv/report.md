# Word Count Report: https://www.gv.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 10,393
- **env_word_count:** 28
- **env_orientation_raw:** 0.27%

## Multi-language alternates declared by site

- `en` → [https://gv.com/](https://gv.com/)

## Sources cited (pages crawled)

1. [https://gv.com/](https://gv.com/) — `en`, 214 tokens, 0 env hits
2. [https://gv.com/about](https://gv.com/about) — `en`, 531 tokens, 2 env hits — keywords: `energy`×1, `climate`×1
3. [https://gv.com/portfolio](https://gv.com/portfolio) — `en`, 1,931 tokens, 10 env hits — keywords: `air`×2, `water`×2, `carbon`×2, `energy`×2, `climate`×2
4. [https://gv.com/portfolio?sector=ai](https://gv.com/portfolio?sector=ai) — `en`, 492 tokens, 0 env hits
5. [https://gv.com/team?team=investing-team](https://gv.com/team?team=investing-team) — `en`, 154 tokens, 0 env hits
6. [https://gv.com/news](https://gv.com/news) — `en`, 312 tokens, 0 env hits
7. [https://gv.com/ai](https://gv.com/ai) — `en`, 391 tokens, 0 env hits
8. [https://gv.com/archive](https://gv.com/archive) — `en`, 1,780 tokens, 3 env hits — keywords: `water`×2, `sustainable`×1
9. [https://gv.com/news-archive](https://gv.com/news-archive) — `en`, 1,780 tokens, 3 env hits — keywords: `water`×2, `sustainable`×1
10. [https://gv.com/press](https://gv.com/press) — `en`, 158 tokens, 0 env hits
11. [https://gv.com/team](https://gv.com/team) — `en`, 408 tokens, 0 env hits
12. [https://gv.com/portfolio?sector=consumer](https://gv.com/portfolio?sector=consumer) — `en`, 512 tokens, 0 env hits
13. [https://gv.com/portfolio?sector=enterprise](https://gv.com/portfolio?sector=enterprise) — `en`, 705 tokens, 0 env hits
14. [https://gv.com/portfolio?sector=frontier-tech](https://gv.com/portfolio?sector=frontier-tech) — `en`, 244 tokens, 10 env hits — keywords: `air`×2, `water`×2, `carbon`×2, `energy`×2, `climate`×2
15. [https://gv.com/portfolio?sector=life-sciences](https://gv.com/portfolio?sector=life-sciences) — `en`, 781 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `water` × 8
- `energy` × 5
- `climate` × 5
- `air` × 4
- `carbon` × 4
- `sustainable` × 2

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
