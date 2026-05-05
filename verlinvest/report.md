# Word Count Report: https://www.verlinvest.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,321
- **env_word_count:** 19
- **env_orientation_raw:** 0.44%

## Multi-language alternates declared by site

- `en` → [https://verlinvest.com/](https://verlinvest.com/)

## Sources cited (pages crawled)

1. [https://verlinvest.com/](https://verlinvest.com/) — `en`, 425 tokens, 0 env hits
2. [https://verlinvest.com/approach](https://verlinvest.com/approach) — `en`, 468 tokens, 5 env hits — keywords: `sustainable`×4, `sustainability`×1
3. [https://verlinvest.com/brands/purplle](https://verlinvest.com/brands/purplle) — `en`, 174 tokens, 0 env hits
4. [https://verlinvest.com/brands/who-gives-a-crap](https://verlinvest.com/brands/who-gives-a-crap) — `en`, 1,415 tokens, 7 env hits — keywords: `sustainable`×5, `environment`×1, `eco-friendly`×1
5. [https://verlinvest.com/brands/genexa](https://verlinvest.com/brands/genexa) — `en`, 121 tokens, 0 env hits
6. [https://verlinvest.com/brands/bludental](https://verlinvest.com/brands/bludental) — `en`, 116 tokens, 0 env hits
7. [https://verlinvest.com/brands/pedego](https://verlinvest.com/brands/pedego) — `en`, 93 tokens, 0 env hits
8. [https://verlinvest.com/brands/byjus](https://verlinvest.com/brands/byjus) — `en`, 141 tokens, 0 env hits
9. [https://verlinvest.com/brands/tom-co](https://verlinvest.com/brands/tom-co) — `en`, 186 tokens, 0 env hits
10. [https://verlinvest.com/brands/wakefit](https://verlinvest.com/brands/wakefit) — `en`, 99 tokens, 0 env hits
11. [https://verlinvest.com/brands/oatly](https://verlinvest.com/brands/oatly) — `en`, 222 tokens, 4 env hits — keywords: `sustainable`×2, `environmentally-friendly`×1, `natural`×1
12. [https://verlinvest.com/brands/k1speed](https://verlinvest.com/brands/k1speed) — `en`, 238 tokens, 0 env hits
13. [https://verlinvest.com/brands/blue-tokai-coffee-roasters](https://verlinvest.com/brands/blue-tokai-coffee-roasters) — `en`, 243 tokens, 3 env hits — keywords: `sustainability`×2, `sustainable`×1
14. [https://verlinvest.com/brands/insomnia-cookies](https://verlinvest.com/brands/insomnia-cookies) — `en`, 215 tokens, 0 env hits
15. [https://verlinvest.com/brands/epigamia](https://verlinvest.com/brands/epigamia) — `en`, 165 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainable` × 12
- `sustainability` × 3
- `environment` × 1
- `eco-friendly` × 1
- `environmentally-friendly` × 1
- `natural` × 1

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
