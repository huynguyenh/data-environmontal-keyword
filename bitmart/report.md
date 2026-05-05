# Word Count Report: https://www.bitmart.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en, pt, ko, ru, es, zh, ja, vi, de, fr, uk, ar, fa (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,413
- **env_word_count:** 4
- **env_orientation_raw:** 0.04%

## Multi-language alternates declared by site

- `en` → [https://www.bitmart.com](https://www.bitmart.com)
- `pt` → [https://www.bitmart.com/pt-BR](https://www.bitmart.com/pt-BR)
- `ko` → [https://www.bitmart.com/ko-KR](https://www.bitmart.com/ko-KR)
- `ru` → [https://www.bitmart.com/ru-RU](https://www.bitmart.com/ru-RU)
- `es` → [https://www.bitmart.com/es-ES](https://www.bitmart.com/es-ES)
- `zh` → [https://www.bitmart.com/zh-TW](https://www.bitmart.com/zh-TW)
- `ja` → [https://www.bitmart.com/ja-JP](https://www.bitmart.com/ja-JP)
- `vi` → [https://www.bitmart.com/vi-VN](https://www.bitmart.com/vi-VN)
- `de` → [https://www.bitmart.com/de-DE](https://www.bitmart.com/de-DE)
- `fr` → [https://www.bitmart.com/fr-FR](https://www.bitmart.com/fr-FR)
- `uk` → [https://www.bitmart.com/uk-UA](https://www.bitmart.com/uk-UA)
- `ar` → [https://www.bitmart.com/ar](https://www.bitmart.com/ar)
- `fa` → [https://www.bitmart.com/fa-IR](https://www.bitmart.com/fa-IR)

## Sources cited (pages crawled)

1. [https://bitmart.com/](https://bitmart.com/) — `en`, 868 tokens, 0 env hits
2. [https://bitmart.com/about](https://bitmart.com/about) — `en`, 302 tokens, 1 env hits — keywords: `environment`×1
3. [https://bitmart.com/earn-overview](https://bitmart.com/earn-overview) — `en`, 830 tokens, 0 env hits
4. [https://bitmart.com/futures/overview](https://bitmart.com/futures/overview) — `en`, 449 tokens, 0 env hits
5. [https://bitmart.com/institutional-services](https://bitmart.com/institutional-services) — `en`, 666 tokens, 0 env hits
6. [https://bitmart.com/internship](https://bitmart.com/internship) — `en`, 744 tokens, 0 env hits
7. [https://bitmart.com/partner](https://bitmart.com/partner) — `en`, 432 tokens, 0 env hits
8. [https://bitmart.com/ai/beacon/landing](https://bitmart.com/ai/beacon/landing) — `en`, 855 tokens, 0 env hits
9. [https://bitmart.com/price/ethereum](https://bitmart.com/price/ethereum) — `en`, 1,138 tokens, 0 env hits
10. [https://bitmart.com/launchpad](https://bitmart.com/launchpad) — `en`, 846 tokens, 1 env hits — keywords: `environment`×1
11. [https://bitmart.com/bmusd](https://bitmart.com/bmusd) — `en`, 921 tokens, 2 env hits — keywords: `sustainable`×2
12. [https://bitmart.com/ai/xinsight](https://bitmart.com/ai/xinsight) — `en`, 1,015 tokens, 0 env hits
13. [https://bitmart.com/futures/BTCUSDT](https://bitmart.com/futures/BTCUSDT) — `en`, 68 tokens, 0 env hits
14. [https://bitmart.com/price/bitcoin](https://bitmart.com/price/bitcoin) — `en`, 1,202 tokens, 0 env hits
15. [https://bitmart.com/pre-market](https://bitmart.com/pre-market) — `en`, 1,077 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environment` × 2
- `sustainable` × 2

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
