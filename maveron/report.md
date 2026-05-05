# Word Count Report: https://www.maveron.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,115
- **env_word_count:** 11
- **env_orientation_raw:** 0.18%

## Multi-language alternates declared by site

- `en` → [https://maveron.com/](https://maveron.com/)

## Sources cited (pages crawled)

1. [https://maveron.com/](https://maveron.com/) — `en`, 813 tokens, 2 env hits — keywords: `energy`×1, `sustainable`×1
2. [https://maveron.com/values](https://maveron.com/values) — `en`, 268 tokens, 1 env hits — keywords: `energy`×1
3. [https://maveron.com/portfolio](https://maveron.com/portfolio) — `en`, 1,399 tokens, 5 env hits — keywords: `energy`×5
4. [https://maveron.com/team](https://maveron.com/team) — `en`, 158 tokens, 0 env hits
5. [https://maveron.com/insights](https://maveron.com/insights) — `en`, 884 tokens, 1 env hits — keywords: `natural`×1
6. [https://maveron.com/portfolio/rec-room](https://maveron.com/portfolio/rec-room) — `en`, 317 tokens, 0 env hits
7. [https://maveron.com/portfolio/lovevery](https://maveron.com/portfolio/lovevery) — `en`, 285 tokens, 0 env hits
8. [https://maveron.com/portfolio/thirty-madison](https://maveron.com/portfolio/thirty-madison) — `en`, 287 tokens, 0 env hits
9. [https://maveron.com/portfolio/pacaso](https://maveron.com/portfolio/pacaso) — `en`, 319 tokens, 0 env hits
10. [https://maveron.com/portfolio/allbirds](https://maveron.com/portfolio/allbirds) — `en`, 295 tokens, 1 env hits — keywords: `sustainability`×1
11. [https://maveron.com/portfolio/two-chairs](https://maveron.com/portfolio/two-chairs) — `en`, 239 tokens, 0 env hits
12. [https://maveron.com/team/anarghya-vardhana](https://maveron.com/team/anarghya-vardhana) — `en`, 279 tokens, 0 env hits
13. [https://maveron.com/team/angie-gabel](https://maveron.com/team/angie-gabel) — `en`, 145 tokens, 0 env hits
14. [https://maveron.com/team/clayton-hess](https://maveron.com/team/clayton-hess) — `en`, 146 tokens, 1 env hits — keywords: `air`×1
15. [https://maveron.com/team/dan-levitan](https://maveron.com/team/dan-levitan) — `en`, 281 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 7
- `sustainable` × 1
- `natural` × 1
- `sustainability` × 1
- `air` × 1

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
