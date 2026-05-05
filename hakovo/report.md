# Word Count Report: https://www.hakovo.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 1
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 546
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://hakovo.com/](https://hakovo.com/)

## Sources cited (pages crawled)

1. [https://hakovo.com/](https://hakovo.com/) — `en`, 546 tokens, 0 env hits
2. [https://hakovo.com/pressroom/world-s-first-japan-indonesia-digital-trade-platform-solution-is-now-available-on-the-market](https://hakovo.com/pressroom/world-s-first-japan-indonesia-digital-trade-platform-solution-is-now-available-on-the-market) — `?`, 0 tokens, 0 env hits
3. [https://hakovo.com/our-vision](https://hakovo.com/our-vision) — `?`, 0 tokens, 0 env hits
4. [https://hakovo.com/smartrace](https://hakovo.com/smartrace) — `?`, 0 tokens, 0 env hits
5. [https://hakovo.com/smartclear](https://hakovo.com/smartclear) — `?`, 0 tokens, 0 env hits
6. [https://hakovo.com/sign-in](https://hakovo.com/sign-in) — `?`, 0 tokens, 0 env hits
7. [https://hakovo.com/smartariff](https://hakovo.com/smartariff) — `?`, 0 tokens, 0 env hits
8. [https://hakovo.com/pressroom/hakovo-honored-at-asean-japan-co-creation-fast-track-pitch-for-pioneering-ai-powered-customs](https://hakovo.com/pressroom/hakovo-honored-at-asean-japan-co-creation-fast-track-pitch-for-pioneering-ai-powered-customs) — `?`, 0 tokens, 0 env hits
9. [https://hakovo.com/smartfreight](https://hakovo.com/smartfreight) — `?`, 0 tokens, 0 env hits
10. [https://hakovo.com/sign-up](https://hakovo.com/sign-up) — `?`, 0 tokens, 0 env hits
11. [https://hakovo.com/new-global-expansion](https://hakovo.com/new-global-expansion) — `?`, 0 tokens, 0 env hits
12. [https://hakovo.com/pressroom](https://hakovo.com/pressroom) — `?`, 0 tokens, 0 env hits
13. [https://hakovo.com/pressroom/hakovo-signs-digital-trade-partnership-with-jfe-shoji-group-empowering-operational-advancement](https://hakovo.com/pressroom/hakovo-signs-digital-trade-partnership-with-jfe-shoji-group-empowering-operational-advancement) — `?`, 0 tokens, 0 env hits
14. [https://hakovo.com/pricing](https://hakovo.com/pricing) — `?`, 0 tokens, 0 env hits
15. [https://hakovo.com/request-demo](https://hakovo.com/request-demo) — `?`, 0 tokens, 0 env hits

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
