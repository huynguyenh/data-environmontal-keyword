# Word Count Report: https://www.cherubic.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en_us, en, zh, ja (primary: `en_us`)
- **translated:** 0
- **total_word_count:** 4,929
- **env_word_count:** 5
- **env_orientation_raw:** 0.10%

## Multi-language alternates declared by site

- `en_us` → [https://cherubic.com/](https://cherubic.com/)
- `en` → [https://cherubic.com/](https://cherubic.com/)
- `zh` → [https://cherubic.com/zh-tw/](https://cherubic.com/zh-tw/)
- `ja` → [https://cherubic.com/ja/](https://cherubic.com/ja/)

## Sources cited (pages crawled)

1. [https://cherubic.com/](https://cherubic.com/) — `en`, 1,802 tokens, 2 env hits — keywords: `energy`×2
2. [https://cherubic.com/about](https://cherubic.com/about) — `en`, 835 tokens, 1 env hits — keywords: `waterloo`×1
3. [https://cherubic.com/zh-tw/about](https://cherubic.com/zh-tw/about) — `ko`, 113 tokens, 0 env hits
4. [https://cherubic.com/company](https://cherubic.com/company) — `en`, 23 tokens, 0 env hits
5. [https://cherubic.com/zh-tw](https://cherubic.com/zh-tw) — `ko`, 244 tokens, 0 env hits
6. [https://cherubic.com/newsroom](https://cherubic.com/newsroom) — `en`, 225 tokens, 0 env hits
7. [https://cherubic.com/zh-tw/company](https://cherubic.com/zh-tw/company) — `en`, 12 tokens, 0 env hits
8. [https://cherubic.com/uncategorized/crypto-research-analyst](https://cherubic.com/uncategorized/crypto-research-analyst) — `en`, 288 tokens, 0 env hits
9. [https://cherubic.com/zh-tw/newsroom](https://cherubic.com/zh-tw/newsroom) — `ko`, 60 tokens, 0 env hits
10. [https://cherubic.com/media](https://cherubic.com/media) — `?`, 0 tokens, 0 env hits
11. [https://cherubic.com/zh-tw/media](https://cherubic.com/zh-tw/media) — `?`, 0 tokens, 0 env hits
12. [https://cherubic.com/category/blog](https://cherubic.com/category/blog) — `en`, 422 tokens, 2 env hits — keywords: `air`×1, `natural`×1
13. [https://cherubic.com/zh-tw/press/matthews-choice-probiotics](https://cherubic.com/zh-tw/press/matthews-choice-probiotics) — `ko`, 73 tokens, 0 env hits
14. [https://cherubic.com/press/hims-hers-spac-ipo](https://cherubic.com/press/hims-hers-spac-ipo) — `en`, 732 tokens, 0 env hits
15. [https://cherubic.com/zh-tw/press/kikitrade-pre-a](https://cherubic.com/zh-tw/press/kikitrade-pre-a) — `ko`, 100 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 2
- `waterloo` × 1
- `air` × 1
- `natural` × 1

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
