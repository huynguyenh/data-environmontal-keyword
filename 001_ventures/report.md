# Word Count Report: https://www.001ventures.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,403
- **env_word_count:** 12
- **env_orientation_raw:** 0.50%

## Multi-language alternates declared by site

- `en` → [https://001ventures.com/](https://001ventures.com/)

## Sources cited (pages crawled)

1. [https://001ventures.com/](https://001ventures.com/) — `en`, 395 tokens, 0 env hits
2. [https://001ventures.com/about-us](https://001ventures.com/about-us) — `en`, 166 tokens, 0 env hits
3. [https://001ventures.com/antler-founder-sustainability-toolkit](https://001ventures.com/antler-founder-sustainability-toolkit) — `en`, 247 tokens, 9 env hits — keywords: `sustainability`×7, `sustainable`×1, `environmental`×1
4. [https://001ventures.com/modulemd](https://001ventures.com/modulemd) — `en`, 117 tokens, 0 env hits
5. [https://001ventures.com/efuse](https://001ventures.com/efuse) — `en`, 127 tokens, 0 env hits
6. [https://001ventures.com/news](https://001ventures.com/news) — `en`, 172 tokens, 1 env hits — keywords: `waterstone`×1
7. [https://001ventures.com/maxime](https://001ventures.com/maxime) — `en`, 79 tokens, 0 env hits
8. [https://001ventures.com/sparkz](https://001ventures.com/sparkz) — `en`, 179 tokens, 2 env hits — keywords: `energy`×2
9. [https://001ventures.com/cortico](https://001ventures.com/cortico) — `en`, 126 tokens, 0 env hits
10. [https://001ventures.com/tyson-2-0](https://001ventures.com/tyson-2-0) — `en`, 208 tokens, 0 env hits
11. [https://001ventures.com/callers](https://001ventures.com/callers) — `?`, 0 tokens, 0 env hits
12. [https://001ventures.com/truverra](https://001ventures.com/truverra) — `en`, 125 tokens, 0 env hits
13. [https://001ventures.com/portfolio](https://001ventures.com/portfolio) — `en`, 26 tokens, 0 env hits
14. [https://001ventures.com/maiden-home](https://001ventures.com/maiden-home) — `en`, 136 tokens, 0 env hits
15. [https://001ventures.com/affiliates](https://001ventures.com/affiliates) — `en`, 300 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 7
- `energy` × 2
- `sustainable` × 1
- `environmental` × 1
- `waterstone` × 1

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
