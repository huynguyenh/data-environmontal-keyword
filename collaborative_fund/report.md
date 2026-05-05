# Word Count Report: https://www.collabfund.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** _not declared by site_
- **translated:** 0
- **total_word_count:** 1,962
- **env_word_count:** 13
- **env_orientation_raw:** 0.66%

## Sources cited (pages crawled)

1. [https://collabfund.com/](https://collabfund.com/) — `en`, 316 tokens, 6 env hits — keywords: `energy`×3, `environmental`×1, `sustainability`×1, `climate`×1
2. [https://collabfund.com/about](https://collabfund.com/about) — `en`, 166 tokens, 3 env hits — keywords: `environmental`×1, `sustainability`×1, `climate`×1
3. [https://collabfund.com/about/craig-shapiro](https://collabfund.com/about/craig-shapiro) — `en`, 311 tokens, 2 env hits — keywords: `recycling`×1, `conservation`×1
4. [https://collabfund.com/about/sophie-bakalar](https://collabfund.com/about/sophie-bakalar) — `en`, 276 tokens, 2 env hits — keywords: `energy`×2
5. [https://collabfund.com/about/morgan-housel](https://collabfund.com/about/morgan-housel) — `en`, 4 tokens, 0 env hits
6. [https://collabfund.com/about/jeff-ullrich](https://collabfund.com/about/jeff-ullrich) — `en`, 4 tokens, 0 env hits
7. [https://collabfund.com/about/ena-brdjanovic](https://collabfund.com/about/ena-brdjanovic) — `mixed`, 4 tokens, 0 env hits
8. [https://collabfund.com/about/nicole-diloreto](https://collabfund.com/about/nicole-diloreto) — `it`, 5 tokens, 0 env hits
9. [https://collabfund.com/about/guy-vidra](https://collabfund.com/about/guy-vidra) — `en`, 284 tokens, 0 env hits
10. [https://collabfund.com/about/alison-rudolph](https://collabfund.com/about/alison-rudolph) — `en`, 4 tokens, 0 env hits
11. [https://collabfund.com/about/craig-dalton](https://collabfund.com/about/craig-dalton) — `en`, 4 tokens, 0 env hits
12. [https://collabfund.com/about/dani-tann](https://collabfund.com/about/dani-tann) — `mixed`, 4 tokens, 0 env hits
13. [https://collabfund.com/about/andrew-montgomery](https://collabfund.com/about/andrew-montgomery) — `en`, 340 tokens, 0 env hits
14. [https://collabfund.com/about/david-cohen](https://collabfund.com/about/david-cohen) — `en`, 236 tokens, 0 env hits
15. [https://collabfund.com/about/martina-stokes](https://collabfund.com/about/martina-stokes) — `en`, 4 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 5
- `environmental` × 2
- `sustainability` × 2
- `climate` × 2
- `recycling` × 1
- `conservation` × 1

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
