# Word Count Report: https://www.htc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 11
- **language_detected:** en
- **languages_available:** vi, es, zh, en, ar, it, nl, ja, ru, fr, tr, pl, de (primary: `vi`)
- **translated:** 0
- **total_word_count:** 1,133
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `vi` → [https://www.htc.com/vn/](https://www.htc.com/vn/)
- `es` → [https://www.htc.com/latam/](https://www.htc.com/latam/)
- `zh` → [https://www.htc.com/cn/](https://www.htc.com/cn/)
- `en` → [https://www.htc.com/au/](https://www.htc.com/au/)
- `ar` → [https://www.htc.com/sa/](https://www.htc.com/sa/)
- `it` → [https://www.htc.com/it/](https://www.htc.com/it/)
- `nl` → [https://www.htc.com/nl/](https://www.htc.com/nl/)
- `ja` → [https://www.htc.com/jp/](https://www.htc.com/jp/)
- `ru` → [https://www.htc.com/cis/](https://www.htc.com/cis/)
- `fr` → [https://www.htc.com/fr/](https://www.htc.com/fr/)
- `tr` → [https://www.htc.com/tr/](https://www.htc.com/tr/)
- `pl` → [https://www.htc.com/pl/](https://www.htc.com/pl/)
- `de` → [https://www.htc.com/de/](https://www.htc.com/de/)

## Sources cited (pages crawled)

1. [https://htc.com/vn](https://htc.com/vn) — `en`, 103 tokens, 0 env hits
2. [https://htc.com/vn/esg](https://htc.com/vn/esg) — `en`, 103 tokens, 0 env hits
3. [https://htc.com/vn/support/support-and-service.html](https://htc.com/vn/support/support-and-service.html) — `en`, 103 tokens, 0 env hits
4. [https://htc.com/](https://htc.com/) — `en`, 103 tokens, 0 env hits
5. [https://htc.com/vn//5g/htc-5g-hub](https://htc.com/vn//5g/htc-5g-hub) — `en`, 103 tokens, 0 env hits
6. [https://htc.com/vn/support](https://htc.com/vn/support) — `en`, 103 tokens, 0 env hits
7. [https://htc.com/vn/smartphones/htc-u11](https://htc.com/vn/smartphones/htc-u11) — `en`, 103 tokens, 0 env hits
8. [https://htc.com/vn/apps](https://htc.com/vn/apps) — `en`, 103 tokens, 0 env hits
9. [https://htc.com/vn/smartphones](https://htc.com/vn/smartphones) — `en`, 103 tokens, 0 env hits
10. [https://htc.com/vn/working](https://htc.com/vn/working) — `en`, 103 tokens, 0 env hits
11. [https://htc.com/vn/region-selection](https://htc.com/vn/region-selection) — `en`, 103 tokens, 0 env hits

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
