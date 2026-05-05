# Word Count Report: https://www.wentworthhall.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,604
- **env_word_count:** 2
- **env_orientation_raw:** 0.08%

## Multi-language alternates declared by site

- `en` → [https://wentworthhall.com/](https://wentworthhall.com/)

## Sources cited (pages crawled)

1. [https://wentworthhall.com/](https://wentworthhall.com/) — `en`, 153 tokens, 0 env hits
2. [https://wentworthhall.com/services](https://wentworthhall.com/services) — `en`, 449 tokens, 1 env hits — keywords: `fertiliser`×1
3. [https://wentworthhall.com/investments](https://wentworthhall.com/investments) — `en`, 108 tokens, 0 env hits
4. [https://wentworthhall.com/history](https://wentworthhall.com/history) — `en`, 226 tokens, 0 env hits
5. [https://wentworthhall.com/team](https://wentworthhall.com/team) — `en`, 48 tokens, 0 env hits
6. [https://wentworthhall.com/blog](https://wentworthhall.com/blog) — `en`, 119 tokens, 0 env hits
7. [https://wentworthhall.com/single-post/2016/03/22/title-title-2](https://wentworthhall.com/single-post/2016/03/22/title-title-2) — `en`, 205 tokens, 0 env hits
8. [https://wentworthhall.com/single-post/2016/03/22/title-title2](https://wentworthhall.com/single-post/2016/03/22/title-title2) — `en`, 207 tokens, 0 env hits
9. [https://wentworthhall.com/single-post/2016/03/22/title-title](https://wentworthhall.com/single-post/2016/03/22/title-title) — `en`, 201 tokens, 0 env hits
10. [https://wentworthhall.com/aylon](https://wentworthhall.com/aylon) — `en`, 197 tokens, 0 env hits
11. [https://wentworthhall.com/rita](https://wentworthhall.com/rita) — `en`, 111 tokens, 0 env hits
12. [https://wentworthhall.com/adam](https://wentworthhall.com/adam) — `en`, 211 tokens, 1 env hits — keywords: `sustainable`×1
13. [https://wentworthhall.com/ian](https://wentworthhall.com/ian) — `en`, 271 tokens, 0 env hits
14. [https://wentworthhall.com/david](https://wentworthhall.com/david) — `en`, 98 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `fertiliser` × 1
- `sustainable` × 1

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
