# Word Count Report: https://www.gogobli.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** id
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,764
- **env_word_count:** 0
- **env_orientation_raw:** 0.00%

## Multi-language alternates declared by site

- `en` → [https://gogobli.com/](https://gogobli.com/)

## Sources cited (pages crawled)

1. [https://gogobli.com/](https://gogobli.com/) — `id`, 467 tokens, 0 env hits
2. [https://gogobli.com/prinsipal.html](https://gogobli.com/prinsipal.html) — `mixed`, 144 tokens, 0 env hits
3. [https://gogobli.com/info-syarat.html](https://gogobli.com/info-syarat.html) — `id`, 1,133 tokens, 0 env hits
4. [https://gogobli.com/p/daftar-outlet](https://gogobli.com/p/daftar-outlet) — `id`, 106 tokens, 0 env hits
5. [https://gogobli.com/tentang-kami.html](https://gogobli.com/tentang-kami.html) — `en`, 186 tokens, 0 env hits
6. [https://gogobli.com/info-kebijakan-privasi.html](https://gogobli.com/info-kebijakan-privasi.html) — `id`, 2,076 tokens, 0 env hits
7. [https://gogobli.com/nutrimax-clear-vision-with-eyebright-herb-60-tablet-11480.html](https://gogobli.com/nutrimax-clear-vision-with-eyebright-herb-60-tablet-11480.html) — `id`, 92 tokens, 0 env hits
8. [https://gogobli.com/nutrimax-clear-vision-with-eyebright-herb-30-tablet-11479.html](https://gogobli.com/nutrimax-clear-vision-with-eyebright-herb-30-tablet-11479.html) — `id`, 92 tokens, 0 env hits
9. [https://gogobli.com/beli-11480-nutrimax-clear-vision-with-eyebright-herb-60-tablet.html](https://gogobli.com/beli-11480-nutrimax-clear-vision-with-eyebright-herb-60-tablet.html) — `id`, 4 tokens, 0 env hits
10. [https://gogobli.com/beli-11479-nutrimax-clear-vision-with-eyebright-herb-30-tablet.html](https://gogobli.com/beli-11479-nutrimax-clear-vision-with-eyebright-herb-30-tablet.html) — `id`, 4 tokens, 0 env hits
11. [https://gogobli.com/reebok-resistance-tube-level-3-cyan-15279.html](https://gogobli.com/reebok-resistance-tube-level-3-cyan-15279.html) — `id`, 92 tokens, 0 env hits
12. [https://gogobli.com/seaquill-allerblaz-30-kapsul-10003.html](https://gogobli.com/seaquill-allerblaz-30-kapsul-10003.html) — `id`, 92 tokens, 0 env hits
13. [https://gogobli.com/total-health-gym-treadmill-manual-tl004ag-11697.html](https://gogobli.com/total-health-gym-treadmill-manual-tl004ag-11697.html) — `id`, 92 tokens, 0 env hits
14. [https://gogobli.com/appeton-weight-gain-adult-vanilla-900-gr-14307.html](https://gogobli.com/appeton-weight-gain-adult-vanilla-900-gr-14307.html) — `id`, 92 tokens, 0 env hits
15. [https://gogobli.com/total-health-gym-home-gym-tlhg001-vkr-11665.html](https://gogobli.com/total-health-gym-home-gym-tlhg001-vkr-11665.html) — `id`, 92 tokens, 0 env hits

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
