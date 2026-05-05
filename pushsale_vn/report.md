# Word Count Report: https://home.pushsale.vn

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** vi
- **languages_available:** vi (primary: `vi`)
- **translated:** 0
- **total_word_count:** 2,259
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `vi` → [https://home.pushsale.vn/](https://home.pushsale.vn/)

## Sources cited (pages crawled)

1. [https://home.pushsale.vn/](https://home.pushsale.vn/) — `vi`, 1,671 tokens, 0 env hits
2. [https://home.pushsale.vn/dothang](https://home.pushsale.vn/dothang) — `vi`, 42 tokens, 0 env hits
3. [https://home.pushsale.vn/cam-on-quy-khach](https://home.pushsale.vn/cam-on-quy-khach) — `vi`, 42 tokens, 0 env hits
4. [https://home.pushsale.vn/tong-quan-hcm](https://home.pushsale.vn/tong-quan-hcm) — `vi`, 42 tokens, 0 env hits
5. [https://home.pushsale.vn/tong-quandothang](https://home.pushsale.vn/tong-quandothang) — `vi`, 42 tokens, 0 env hits
6. [https://home.pushsale.vn/tong-quan.dothang](https://home.pushsale.vn/tong-quan.dothang) — `vi`, 42 tokens, 0 env hits
7. [https://home.pushsale.vn/33](https://home.pushsale.vn/33) — `vi`, 42 tokens, 0 env hits
8. [https://home.pushsale.vn/weilaiya](https://home.pushsale.vn/weilaiya) — `vi`, 42 tokens, 0 env hits
9. [https://home.pushsale.vn/giai-phap-tong-the](https://home.pushsale.vn/giai-phap-tong-the) — `vi`, 42 tokens, 0 env hits
10. [https://home.pushsale.vn/tong-quan-30](https://home.pushsale.vn/tong-quan-30) — `vi`, 42 tokens, 0 env hits
11. [https://home.pushsale.vn/tong-quan-31](https://home.pushsale.vn/tong-quan-31) — `vi`, 42 tokens, 0 env hits
12. [https://home.pushsale.vn/tong-quan-tacongbang](https://home.pushsale.vn/tong-quan-tacongbang) — `vi`, 42 tokens, 0 env hits
13. [https://home.pushsale.vn/ceodashboard](https://home.pushsale.vn/ceodashboard) — `vi`, 42 tokens, 0 env hits
14. [https://home.pushsale.vn/tong-quan-a0011](https://home.pushsale.vn/tong-quan-a0011) — `vi`, 42 tokens, 0 env hits
15. [https://home.pushsale.vn/tong-quan-a0013](https://home.pushsale.vn/tong-quan-a0013) — `vi`, 42 tokens, 0 env hits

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
