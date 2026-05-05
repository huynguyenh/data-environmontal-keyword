# Word Count Report: https://www.gxpartners.vc

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** pt
- **languages_available:** ja (primary: `ja`)
- **translated:** 0
- **total_word_count:** 1,463
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `ja` → [https://gxpartners.vc/](https://gxpartners.vc/)

## Sources cited (pages crawled)

1. [https://gxpartners.vc/](https://gxpartners.vc/) — `pt`, 274 tokens, 0 env hits
2. [https://gxpartners.vc/vision.html](https://gxpartners.vc/vision.html) — `pt`, 118 tokens, 0 env hits
3. [https://gxpartners.vc/omori.html](https://gxpartners.vc/omori.html) — `mixed`, 18 tokens, 0 env hits
4. [https://gxpartners.vc/ochi.html](https://gxpartners.vc/ochi.html) — `sv`, 9 tokens, 0 env hits
5. [https://gxpartners.vc/en.html](https://gxpartners.vc/en.html) — `en`, 244 tokens, 0 env hits
6. [https://gxpartners.vc/terai.html](https://gxpartners.vc/terai.html) — `pt`, 96 tokens, 0 env hits
7. [https://gxpartners.vc/fukuda.html](https://gxpartners.vc/fukuda.html) — `tr`, 5 tokens, 0 env hits
8. [https://gxpartners.vc/tsuchiya.html](https://gxpartners.vc/tsuchiya.html) — `sv`, 11 tokens, 0 env hits
9. [https://gxpartners.vc/oomagari.html](https://gxpartners.vc/oomagari.html) — `pt`, 68 tokens, 0 env hits
10. [https://gxpartners.vc/nakahara.html](https://gxpartners.vc/nakahara.html) — `pt`, 85 tokens, 0 env hits
11. [https://gxpartners.vc/kishihara.html](https://gxpartners.vc/kishihara.html) — `pt`, 159 tokens, 0 env hits
12. [https://gxpartners.vc/matsuda.html](https://gxpartners.vc/matsuda.html) — `pt`, 82 tokens, 0 env hits
13. [https://gxpartners.vc/yoshino.html](https://gxpartners.vc/yoshino.html) — `no`, 11 tokens, 0 env hits
14. [https://gxpartners.vc/nakamura.html](https://gxpartners.vc/nakamura.html) — `id`, 9 tokens, 0 env hits
15. [https://gxpartners.vc/index.html](https://gxpartners.vc/index.html) — `pt`, 274 tokens, 0 env hits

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
