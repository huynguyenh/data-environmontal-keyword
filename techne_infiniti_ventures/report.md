# Word Count Report: https://techne.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,992
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://techne.vc/](https://techne.vc/)

## Sources cited (pages crawled)

1. [https://techne.vc/](https://techne.vc/) — `en`, 410 tokens, 0 env hits
2. [https://techne.vc/thesis](https://techne.vc/thesis) — `en`, 341 tokens, 0 env hits
3. [https://techne.vc/whats-in-a-name%3F](https://techne.vc/whats-in-a-name%3F) — `en`, 360 tokens, 0 env hits
4. [https://techne.vc/news](https://techne.vc/news) — `en`, 2,052 tokens, 0 env hits
5. [https://techne.vc/team](https://techne.vc/team) — `en`, 583 tokens, 0 env hits
6. [https://techne.vc/home](https://techne.vc/home) — `en`, 410 tokens, 0 env hits
7. [https://techne.vc/scaler-%26-studio](https://techne.vc/scaler-%26-studio) — `en`, 376 tokens, 0 env hits
8. [https://techne.vc/ols/products](https://techne.vc/ols/products) — `en`, 410 tokens, 0 env hits
9. [https://techne.vc/eric-ball](https://techne.vc/eric-ball) — `en`, 310 tokens, 0 env hits
10. [https://techne.vc/mark-zawacki](https://techne.vc/mark-zawacki) — `en`, 312 tokens, 0 env hits
11. [https://techne.vc/mark-sullivan](https://techne.vc/mark-sullivan) — `en`, 295 tokens, 0 env hits
12. [https://techne.vc/gautam-ranganathan](https://techne.vc/gautam-ranganathan) — `en`, 160 tokens, 0 env hits
13. [https://techne.vc/dipesh-gupta](https://techne.vc/dipesh-gupta) — `en`, 320 tokens, 0 env hits
14. [https://techne.vc/sudhir-kadam](https://techne.vc/sudhir-kadam) — `en`, 261 tokens, 0 env hits
15. [https://techne.vc/manish-gupta](https://techne.vc/manish-gupta) — `en`, 392 tokens, 0 env hits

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
