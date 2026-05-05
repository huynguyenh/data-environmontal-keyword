# Word Count Report: https://www.mostfund.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 3,050
- **env_word_count:** 36
- **env_orientation_raw:** 1.18%

## Sources cited (pages crawled)

1. [https://mostfund.vc/](https://mostfund.vc/) — `en`, 248 tokens, 0 env hits
2. [https://mostfund.vc/esgresearcheng](https://mostfund.vc/esgresearcheng) — `en`, 1,184 tokens, 34 env hits — keywords: `environmental`×9, `sustainability`×5, `sustainable`×4, `waste`×3, `carbon`×2, `emissions`×2, `energy`×2, `environment`×2, `climate`×1, `recycling`×1, `water`×1, `air`×1, `pollution`×1
3. [https://mostfund.vc/esgresearch](https://mostfund.vc/esgresearch) — `ru`, 130 tokens, 0 env hits
4. [https://mostfund.vc/ru](https://mostfund.vc/ru) — `ru`, 121 tokens, 0 env hits
5. [https://mostfund.vc/research-english](https://mostfund.vc/research-english) — `en`, 975 tokens, 2 env hits — keywords: `environment`×1, `sustainable`×1
6. [https://mostfund.vc/venturedebt](https://mostfund.vc/venturedebt) — `?`, 0 tokens, 0 env hits
7. [https://mostfund.vc/reasearchalmatyrus](https://mostfund.vc/reasearchalmatyrus) — `?`, 0 tokens, 0 env hits
8. [https://mostfund.vc/research](https://mostfund.vc/research) — `ru`, 38 tokens, 0 env hits
9. [https://mostfund.vc/research-kz](https://mostfund.vc/research-kz) — `uk`, 26 tokens, 0 env hits
10. [https://mostfund.vc/ira-rus](https://mostfund.vc/ira-rus) — `en`, 4 tokens, 0 env hits
11. [https://mostfund.vc/ira](https://mostfund.vc/ira) — `en`, 4 tokens, 0 env hits
12. [https://mostfund.vc/venturedebtsuccess](https://mostfund.vc/venturedebtsuccess) — `ru`, 19 tokens, 0 env hits
13. [https://mostfund.vc/reasearchalmatyru](https://mostfund.vc/reasearchalmatyru) — `ru`, 51 tokens, 0 env hits
14. [https://mostfund.vc/page55503407.html](https://mostfund.vc/page55503407.html) — `tl`, 2 tokens, 0 env hits
15. [https://mostfund.vc/en](https://mostfund.vc/en) — `en`, 248 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `environmental` × 9
- `sustainable` × 5
- `sustainability` × 5
- `waste` × 3
- `environment` × 3
- `carbon` × 2
- `emissions` × 2
- `energy` × 2
- `climate` × 1
- `recycling` × 1
- `water` × 1
- `air` × 1
- `pollution` × 1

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
