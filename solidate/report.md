# Word Count Report: https://www.solidate.net

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** zh-cn
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 609
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Sources cited (pages crawled)

1. [https://solidate.net/](https://solidate.net/) — `zh-cn`, 143 tokens, 0 env hits
2. [https://solidate.net/yqfk/list.html](https://solidate.net/yqfk/list.html) — `zh-cn`, 42 tokens, 0 env hits
3. [https://solidate.net/2025/0424/c10100a143359/page.html](https://solidate.net/2025/0424/c10100a143359/page.html) — `zh-cn`, 29 tokens, 0 env hits
4. [https://solidate.net/2025/0516/c4960a144113/page.html](https://solidate.net/2025/0516/c4960a144113/page.html) — `zh-cn`, 24 tokens, 0 env hits
5. [https://solidate.net/779/list.html](https://solidate.net/779/list.html) — `zh-cn`, 24 tokens, 0 env hits
6. [https://solidate.net/2025/0328/c10100a142367/page.html](https://solidate.net/2025/0328/c10100a142367/page.html) — `zh-cn`, 34 tokens, 0 env hits
7. [https://solidate.net/2024/1111/c10089a138203/page.html](https://solidate.net/2024/1111/c10089a138203/page.html) — `zh-cn`, 19 tokens, 0 env hits
8. [https://solidate.net/lxwm_10110/list.html](https://solidate.net/lxwm_10110/list.html) — `zh-cn`, 25 tokens, 0 env hits
9. [https://solidate.net/11021/list.html](https://solidate.net/11021/list.html) — `zh-cn`, 26 tokens, 0 env hits
10. [https://solidate.net/yjsjy/list.html](https://solidate.net/yjsjy/list.html) — `mixed`, 71 tokens, 0 env hits
11. [https://solidate.net/2023/0909/c10088a118269/page.html](https://solidate.net/2023/0909/c10088a118269/page.html) — `zh-cn`, 25 tokens, 0 env hits
12. [https://solidate.net/2024/1115/c10089a138509/page.html](https://solidate.net/2024/1115/c10089a138509/page.html) — `zh-cn`, 20 tokens, 0 env hits
13. [https://solidate.net/xscg/list.html](https://solidate.net/xscg/list.html) — `zh-cn`, 47 tokens, 0 env hits
14. [https://solidate.net/2025/0424/c10100a143360/page.html](https://solidate.net/2025/0424/c10100a143360/page.html) — `zh-cn`, 31 tokens, 0 env hits
15. [https://solidate.net/718/list.html](https://solidate.net/718/list.html) — `zh-cn`, 49 tokens, 0 env hits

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
