# Word Count Report: https://www.lingotto.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 10,470
- **env_word_count:** 6
- **env_orientation_raw:** 0.06%

## Sources cited (pages crawled)

1. [https://lingotto.com/](https://lingotto.com/) — `en`, 666 tokens, 0 env hits
2. [https://lingotto.com/innovation-aboutus](https://lingotto.com/innovation-aboutus) — `en`, 525 tokens, 0 env hits
3. [https://lingotto.com/who-we-are](https://lingotto.com/who-we-are) — `en`, 607 tokens, 1 env hits — keywords: `environment`×1
4. [https://lingotto.com/innovation/who-we-are](https://lingotto.com/innovation/who-we-are) — `en`, 779 tokens, 0 env hits
5. [https://lingotto.com/media](https://lingotto.com/media) — `en`, 493 tokens, 0 env hits
6. [https://lingotto.com/art-collection](https://lingotto.com/art-collection) — `en`, 582 tokens, 1 env hits — keywords: `preserve`×1
7. [https://lingotto.com/innovation](https://lingotto.com/innovation) — `en`, 525 tokens, 0 env hits
8. [https://lingotto.com/managing-partners](https://lingotto.com/managing-partners) — `en`, 1,435 tokens, 0 env hits
9. [https://lingotto.com/innovation/portfolio](https://lingotto.com/innovation/portfolio) — `en`, 366 tokens, 0 env hits
10. [https://lingotto.com/board-of-directors](https://lingotto.com/board-of-directors) — `en`, 792 tokens, 0 env hits
11. [https://lingotto.com/innovation/team](https://lingotto.com/innovation/team) — `en`, 1,094 tokens, 0 env hits
12. [https://lingotto.com/innovation/news-and-press](https://lingotto.com/innovation/news-and-press) — `en`, 837 tokens, 4 env hits — keywords: `energy`×2, `sustainability`×2
13. [https://lingotto.com/our-strategies](https://lingotto.com/our-strategies) — `en`, 470 tokens, 0 env hits
14. [https://lingotto.com/regulatory-disclosures](https://lingotto.com/regulatory-disclosures) — `en`, 393 tokens, 0 env hits
15. [https://lingotto.com/art-collection/tree-of-knowledge](https://lingotto.com/art-collection/tree-of-knowledge) — `en`, 906 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `sustainability` × 2
- `environment` × 1
- `preserve` × 1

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
