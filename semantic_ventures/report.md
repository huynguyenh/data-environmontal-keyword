# Word Count Report: https://www.semantic.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 13
- **language_detected:** ca
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,075
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://semantic.vc/](https://semantic.vc/)

## Sources cited (pages crawled)

1. [https://semantic.vc/](https://semantic.vc/) — `en`, 13 tokens, 0 env hits
2. [https://semantic.vc/blog-horizon/2014/8/28/clayton-lee-featured-in-canon-magazine-xddjh](https://semantic.vc/blog-horizon/2014/8/28/clayton-lee-featured-in-canon-magazine-xddjh) — `mixed`, 168 tokens, 0 env hits
3. [https://semantic.vc/welcome](https://semantic.vc/welcome) — `en`, 13 tokens, 0 env hits
4. [https://semantic.vc/blog-horizon](https://semantic.vc/blog-horizon) — `ca`, 103 tokens, 0 env hits
5. [https://semantic.vc/blog-horizon/2014/8/28/inertia-named-to-canon-mags-top-100-albums-of-the-decade-fle5b](https://semantic.vc/blog-horizon/2014/8/28/inertia-named-to-canon-mags-top-100-albums-of-the-decade-fle5b) — `ca`, 106 tokens, 0 env hits
6. [https://semantic.vc/blog-horizon/2014/8/28/gravity-out-now-t8x79](https://semantic.vc/blog-horizon/2014/8/28/gravity-out-now-t8x79) — `ca`, 166 tokens, 0 env hits
7. [https://semantic.vc/blog-horizon/2014/8/28/new-gravity-tour-dates-posted-yp5f4](https://semantic.vc/blog-horizon/2014/8/28/new-gravity-tour-dates-posted-yp5f4) — `ca`, 200 tokens, 0 env hits
8. [https://semantic.vc/media-horizon](https://semantic.vc/media-horizon) — `ca`, 5 tokens, 0 env hits
9. [https://semantic.vc/gallery-horizon](https://semantic.vc/gallery-horizon) — `en`, 12 tokens, 0 env hits
10. [https://semantic.vc/live-horizon](https://semantic.vc/live-horizon) — `en`, 6 tokens, 0 env hits
11. [https://semantic.vc/readme-horizon](https://semantic.vc/readme-horizon) — `en`, 1,075 tokens, 0 env hits
12. [https://semantic.vc/blog-horizon?author=5a3026ad5e0ed81e51e45518](https://semantic.vc/blog-horizon?author=5a3026ad5e0ed81e51e45518) — `ca`, 105 tokens, 0 env hits
13. [https://semantic.vc/blog-horizon?author=](https://semantic.vc/blog-horizon?author=) — `ca`, 103 tokens, 0 env hits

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
