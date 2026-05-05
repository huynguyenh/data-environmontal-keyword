# Word Count Report: https://www.vpam.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** en, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,728
- **env_word_count:** 4
- **env_orientation_raw:** 0.23%

## Multi-language alternates declared by site

- `en` → [https://www.vpam.com/](https://www.vpam.com/)
- `vi` → [https://www.vpam.com/vi](https://www.vpam.com/vi)

## Sources cited (pages crawled)

1. [https://vpam.com/](https://vpam.com/) — `en`, 695 tokens, 1 env hits — keywords: `environments`×1
2. [https://vpam.com/expertise](https://vpam.com/expertise) — `en`, 334 tokens, 3 env hits — keywords: `sustainable`×1, `sustainability`×1, `environmental`×1
3. [https://vpam.com/news](https://vpam.com/news) — `en`, 223 tokens, 0 env hits
4. [https://vpam.com/my-account](https://vpam.com/my-account) — `en`, 26 tokens, 0 env hits
5. [https://vpam.com/news/test-1](https://vpam.com/news/test-1) — `en`, 18 tokens, 0 env hits
6. [https://vpam.com/news/news-title-06](https://vpam.com/news/news-title-06) — `en`, 72 tokens, 0 env hits
7. [https://vpam.com/news/news-title-05](https://vpam.com/news/news-title-05) — `en`, 72 tokens, 0 env hits
8. [https://vpam.com/news/news-title-04](https://vpam.com/news/news-title-04) — `en`, 72 tokens, 0 env hits
9. [https://vpam.com/news/news-title-03](https://vpam.com/news/news-title-03) — `en`, 72 tokens, 0 env hits
10. [https://vpam.com/news/news-title-02](https://vpam.com/news/news-title-02) — `en`, 72 tokens, 0 env hits
11. [https://vpam.com/news/news-title-01](https://vpam.com/news/news-title-01) — `en`, 72 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environments` × 1
- `sustainable` × 1
- `sustainability` × 1
- `environmental` × 1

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
