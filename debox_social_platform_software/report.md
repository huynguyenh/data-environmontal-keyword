# Word Count Report: https://www.debox.pro

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** da
- **languages_available:** en, zh, ko, vi (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,157
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://debox.pro/](https://debox.pro/)
- `zh` → [https://debox.pro/?lang=zh](https://debox.pro/?lang=zh)
- `ko` → [https://debox.pro/?lang=korean](https://debox.pro/?lang=korean)
- `vi` → [https://debox.pro/?lang=vietnamese](https://debox.pro/?lang=vietnamese)

## Sources cited (pages crawled)

1. [https://debox.pro/](https://debox.pro/) — `sv`, 373 tokens, 0 env hits
2. [https://debox.pro/vBOX](https://debox.pro/vBOX) — `mixed`, 6 tokens, 0 env hits
3. [https://debox.pro/download](https://debox.pro/download) — `mixed`, 161 tokens, 0 env hits
4. [https://debox.pro/deland](https://debox.pro/deland) — `de`, 6 tokens, 0 env hits
5. [https://debox.pro/shares](https://debox.pro/shares) — `en`, 7 tokens, 0 env hits
6. [https://debox.pro/assistance](https://debox.pro/assistance) — `da`, 471 tokens, 0 env hits
7. [https://debox.pro/services](https://debox.pro/services) — `en`, 2,753 tokens, 0 env hits
8. [https://debox.pro/announcements](https://debox.pro/announcements) — `no`, 36 tokens, 0 env hits
9. [https://debox.pro/cooperation](https://debox.pro/cooperation) — `sv`, 200 tokens, 0 env hits
10. [https://debox.pro/premiums](https://debox.pro/premiums) — `sv`, 34 tokens, 0 env hits
11. [https://debox.pro/premium](https://debox.pro/premium) — `da`, 66 tokens, 0 env hits
12. [https://debox.pro/vBOX/market](https://debox.pro/vBOX/market) — `nl`, 2 tokens, 0 env hits
13. [https://debox.pro/announcements/detail](https://debox.pro/announcements/detail) — `no`, 29 tokens, 0 env hits
14. [https://debox.pro/nft-market](https://debox.pro/nft-market) — `en`, 7 tokens, 0 env hits
15. [https://debox.pro/ranking](https://debox.pro/ranking) — `en`, 6 tokens, 0 env hits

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
