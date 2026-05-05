# Word Count Report: https://mirai.sparx.co.jp/en

## Summary

- **crawl_status:** partial
- **pages_crawled:** 10
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,375
- **env_word_count:** 23
- **env_orientation_raw:** 0.36%

## Multi-language alternates declared by site

- `en` → [https://mirai.sparx.co.jp/en](https://mirai.sparx.co.jp/en)

## Sources cited (pages crawled)

1. [https://mirai.sparx.co.jp/en](https://mirai.sparx.co.jp/en) — `en`, 614 tokens, 4 env hits — keywords: `emissions`×2, `carbon`×1, `climate`×1
2. [https://mirai.sparx.co.jp/](https://mirai.sparx.co.jp/) — `pt`, 592 tokens, 0 env hits
3. [https://mirai.sparx.co.jp/en/investment](https://mirai.sparx.co.jp/en/investment) — `en`, 1,035 tokens, 7 env hits — keywords: `carbon`×4, `energy`×2, `solar`×1
4. [https://mirai.sparx.co.jp/en/business](https://mirai.sparx.co.jp/en/business) — `en`, 374 tokens, 4 env hits — keywords: `sustainable`×2, `carbon`×2
5. [https://mirai.sparx.co.jp/en/news](https://mirai.sparx.co.jp/en/news) — `en`, 602 tokens, 4 env hits — keywords: `emissions`×1, `carbon`×1, `solar`×1, `environments`×1
6. [https://mirai.sparx.co.jp/business](https://mirai.sparx.co.jp/business) — `pt`, 314 tokens, 0 env hits
7. [https://mirai.sparx.co.jp/investment](https://mirai.sparx.co.jp/investment) — `pt`, 938 tokens, 0 env hits
8. [https://mirai.sparx.co.jp/news](https://mirai.sparx.co.jp/news) — `pt`, 700 tokens, 0 env hits
9. [https://mirai.sparx.co.jp/en/detail/2454.html](https://mirai.sparx.co.jp/en/detail/2454.html) — `?`, 0 tokens, 0 env hits
10. [https://mirai.sparx.co.jp/en/index.html](https://mirai.sparx.co.jp/en/index.html) — `en`, 614 tokens, 4 env hits — keywords: `emissions`×2, `carbon`×1, `climate`×1
11. [https://mirai.sparx.co.jp/en/index_2.html](https://mirai.sparx.co.jp/en/index_2.html) — `?`, 0 tokens, 0 env hits
12. [https://mirai.sparx.co.jp/en/index_3.html](https://mirai.sparx.co.jp/en/index_3.html) — `?`, 0 tokens, 0 env hits
13. [https://mirai.sparx.co.jp/en/index_5.html](https://mirai.sparx.co.jp/en/index_5.html) — `?`, 0 tokens, 0 env hits
14. [https://mirai.sparx.co.jp/detail/2451.html](https://mirai.sparx.co.jp/detail/2451.html) — `?`, 0 tokens, 0 env hits
15. [https://mirai.sparx.co.jp/index.html](https://mirai.sparx.co.jp/index.html) — `pt`, 592 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `carbon` × 9
- `emissions` × 5
- `climate` × 2
- `energy` × 2
- `solar` × 2
- `sustainable` × 2
- `environments` × 1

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
