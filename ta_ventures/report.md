# Word Count Report: https://taventures.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 6,376
- **env_word_count:** 1
- **env_orientation_raw:** 0.02%

## Sources cited (pages crawled)

1. [https://taventures.vc/](https://taventures.vc/) — `en`, 552 tokens, 0 env hits
2. [https://taventures.vc/about](https://taventures.vc/about) — `en`, 450 tokens, 0 env hits
3. [https://taventures.vc/press](https://taventures.vc/press) — `en`, 178 tokens, 0 env hits
4. [https://taventures.vc/team](https://taventures.vc/team) — `en`, 1,007 tokens, 0 env hits
5. [https://taventures.vc/learning](https://taventures.vc/learning) — `en`, 760 tokens, 0 env hits
6. [https://taventures.vc/portfolio](https://taventures.vc/portfolio) — `en`, 109 tokens, 0 env hits
7. [https://taventures.vc/learning/books](https://taventures.vc/learning/books) — `en`, 568 tokens, 0 env hits
8. [https://taventures.vc/learning/podcasts](https://taventures.vc/learning/podcasts) — `en`, 483 tokens, 0 env hits
9. [https://taventures.vc/learning/blogs](https://taventures.vc/learning/blogs) — `en`, 325 tokens, 0 env hits
10. [https://taventures.vc/learning/newsletters](https://taventures.vc/learning/newsletters) — `en`, 342 tokens, 0 env hits
11. [https://taventures.vc/learning/accelerators](https://taventures.vc/learning/accelerators) — `en`, 448 tokens, 1 env hits — keywords: `energy`×1
12. [https://taventures.vc/learning/conferences](https://taventures.vc/learning/conferences) — `en`, 191 tokens, 0 env hits
13. [https://taventures.vc/press/ta-ventures-has-led-the-3m-round-in-flash-coffee](https://taventures.vc/press/ta-ventures-has-led-the-3m-round-in-flash-coffee) — `en`, 245 tokens, 0 env hits
14. [https://taventures.vc/press/destinus-acquires-aerialtronics](https://taventures.vc/press/destinus-acquires-aerialtronics) — `en`, 355 tokens, 0 env hits
15. [https://taventures.vc/press/aescape-secures-83mm-in-strategic-funding-announces-u-s-expansion-with-equinox](https://taventures.vc/press/aescape-secures-83mm-in-strategic-funding-announces-u-s-expansion-with-equinox) — `en`, 363 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 1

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
