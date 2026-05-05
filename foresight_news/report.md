# Word Count Report: https://foresightnews.pro

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** vi
- **languages_available:** zh (primary: `zh`)
- **translated:** 0
- **total_word_count:** 8,886
- **env_word_count:** 3
- **env_orientation_raw:** 0.03%

## Multi-language alternates declared by site

- `zh` → [https://foresightnews.pro/](https://foresightnews.pro/)

## Sources cited (pages crawled)

1. [https://foresightnews.pro/](https://foresightnews.pro/) — `vi`, 586 tokens, 0 env hits
2. [https://foresightnews.pro/event](https://foresightnews.pro/event) — `vi`, 228 tokens, 0 env hits
3. [https://foresightnews.pro/mix](https://foresightnews.pro/mix) — `zh-cn`, 189 tokens, 0 env hits
4. [https://foresightnews.pro/article/detail/96796](https://foresightnews.pro/article/detail/96796) — `zh-cn`, 256 tokens, 0 env hits
5. [https://foresightnews.pro/wiki](https://foresightnews.pro/wiki) — `vi`, 266 tokens, 0 env hits
6. [https://foresightnews.pro/article/detail/96801](https://foresightnews.pro/article/detail/96801) — `zh-cn`, 395 tokens, 0 env hits
7. [https://foresightnews.pro/news](https://foresightnews.pro/news) — `vi`, 1,882 tokens, 0 env hits
8. [https://foresightnews.pro/Notification](https://foresightnews.pro/Notification) — `vi`, 586 tokens, 0 env hits
9. [https://foresightnews.pro/block/sol](https://foresightnews.pro/block/sol) — `?`, 0 tokens, 0 env hits
10. [https://foresightnews.pro/mint](https://foresightnews.pro/mint) — `en`, 79 tokens, 0 env hits
11. [https://foresightnews.pro/article/detail/96813](https://foresightnews.pro/article/detail/96813) — `vi`, 308 tokens, 0 env hits
12. [https://foresightnews.pro/cma](https://foresightnews.pro/cma) — `en`, 290 tokens, 0 env hits
13. [https://foresightnews.pro/povs](https://foresightnews.pro/povs) — `en`, 2,904 tokens, 3 env hits — keywords: `emissions`×2, `environment`×1
14. [https://foresightnews.pro/airdropnews](https://foresightnews.pro/airdropnews) — `vi`, 858 tokens, 0 env hits
15. [https://foresightnews.pro/block/hk](https://foresightnews.pro/block/hk) — `vi`, 59 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `emissions` × 2
- `environment` × 1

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
