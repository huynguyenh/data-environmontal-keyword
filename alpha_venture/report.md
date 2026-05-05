# Word Count Report: https://www.alphaventure.vc

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,928
- **env_word_count:** 6
- **env_orientation_raw:** 0.31%

## Multi-language alternates declared by site

- `en` → [https://alphaventure.vc/](https://alphaventure.vc/)

## Sources cited (pages crawled)

1. [https://alphaventure.vc/](https://alphaventure.vc/) — `en`, 346 tokens, 0 env hits
2. [https://alphaventure.vc/apply](https://alphaventure.vc/apply) — `en`, 158 tokens, 0 env hits
3. [https://alphaventure.vc/portfolio](https://alphaventure.vc/portfolio) — `ca`, 2 tokens, 0 env hits
4. [https://alphaventure.vc/investors](https://alphaventure.vc/investors) — `en`, 271 tokens, 4 env hits — keywords: `energy`×4
5. [https://alphaventure.vc/404](https://alphaventure.vc/404) — `?`, 0 tokens, 0 env hits
6. [https://alphaventure.vc/application-successful](https://alphaventure.vc/application-successful) — `ca`, 2 tokens, 0 env hits
7. [https://alphaventure.vc/portfolio/aloja](https://alphaventure.vc/portfolio/aloja) — `en`, 177 tokens, 0 env hits
8. [https://alphaventure.vc/portfolio/grantspider](https://alphaventure.vc/portfolio/grantspider) — `en`, 142 tokens, 1 env hits — keywords: `waste`×1
9. [https://alphaventure.vc/portfolio/nowvision-ai](https://alphaventure.vc/portfolio/nowvision-ai) — `en`, 97 tokens, 0 env hits
10. [https://alphaventure.vc/portfolio/levigata](https://alphaventure.vc/portfolio/levigata) — `en`, 124 tokens, 0 env hits
11. [https://alphaventure.vc/portfolio/memoriae](https://alphaventure.vc/portfolio/memoriae) — `en`, 149 tokens, 0 env hits
12. [https://alphaventure.vc/portfolio/rodsociety](https://alphaventure.vc/portfolio/rodsociety) — `en`, 114 tokens, 1 env hits — keywords: `waters`×1
13. [https://alphaventure.vc/portfolio/dommio](https://alphaventure.vc/portfolio/dommio) — `en`, 115 tokens, 0 env hits
14. [https://alphaventure.vc/portfolio/kosuke](https://alphaventure.vc/portfolio/kosuke) — `en`, 91 tokens, 0 env hits
15. [https://alphaventure.vc/portfolio/numonis](https://alphaventure.vc/portfolio/numonis) — `en`, 140 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 4
- `waste` × 1
- `waters` × 1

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
