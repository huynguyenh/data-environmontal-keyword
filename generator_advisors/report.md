# Word Count Report: https://www.generatoradvisors.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,336
- **env_word_count:** 8
- **env_orientation_raw:** 0.60%

## Multi-language alternates declared by site

- `en` → [https://generatoradvisors.com/](https://generatoradvisors.com/)

## Sources cited (pages crawled)

1. [https://generatoradvisors.com/](https://generatoradvisors.com/) — `en`, 163 tokens, 0 env hits
2. [https://generatoradvisors.com/plant-provisions](https://generatoradvisors.com/plant-provisions) — `en`, 75 tokens, 0 env hits
3. [https://generatoradvisors.com/climate-alpha](https://generatoradvisors.com/climate-alpha) — `en`, 83 tokens, 7 env hits — keywords: `climate`×7
4. [https://generatoradvisors.com/apizza](https://generatoradvisors.com/apizza) — `en`, 56 tokens, 0 env hits
5. [https://generatoradvisors.com/ac-ventures](https://generatoradvisors.com/ac-ventures) — `en`, 154 tokens, 0 env hits
6. [https://generatoradvisors.com/atum-venture](https://generatoradvisors.com/atum-venture) — `en`, 58 tokens, 1 env hits — keywords: `energy`×1
7. [https://generatoradvisors.com/capacitor](https://generatoradvisors.com/capacitor) — `en`, 57 tokens, 0 env hits
8. [https://generatoradvisors.com/xnode](https://generatoradvisors.com/xnode) — `en`, 69 tokens, 0 env hits
9. [https://generatoradvisors.com/modernguild](https://generatoradvisors.com/modernguild) — `en`, 75 tokens, 0 env hits
10. [https://generatoradvisors.com/ubqt](https://generatoradvisors.com/ubqt) — `en`, 121 tokens, 0 env hits
11. [https://generatoradvisors.com/play-future-fund](https://generatoradvisors.com/play-future-fund) — `en`, 99 tokens, 0 env hits
12. [https://generatoradvisors.com/spartan-group](https://generatoradvisors.com/spartan-group) — `en`, 64 tokens, 0 env hits
13. [https://generatoradvisors.com/university-bridge](https://generatoradvisors.com/university-bridge) — `en`, 72 tokens, 0 env hits
14. [https://generatoradvisors.com/city-of-darkness](https://generatoradvisors.com/city-of-darkness) — `en`, 48 tokens, 0 env hits
15. [https://generatoradvisors.com/r2vp](https://generatoradvisors.com/r2vp) — `en`, 142 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 7
- `energy` × 1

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
