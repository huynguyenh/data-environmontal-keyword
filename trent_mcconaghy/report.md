# Word Count Report: https://trent.st

## Summary

- **crawl_status:** partial
- **pages_crawled:** 7
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,547
- **env_word_count:** 13
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://trent.st/](https://trent.st/)

## Sources cited (pages crawled)

1. [https://trent.st/](https://trent.st/) — `en`, 1,101 tokens, 2 env hits — keywords: `solarpunk`×1, `sustainability`×1
2. [https://trent.st/www.oceanprotocol.com](https://trent.st/www.oceanprotocol.com) — `?`, 0 tokens, 0 env hits
3. [https://trent.st/index.html](https://trent.st/index.html) — `en`, 1,101 tokens, 2 env hits — keywords: `solarpunk`×1, `sustainability`×1
4. [https://trent.st/talks/index.html](https://trent.st/talks/index.html) — `en`, 6,036 tokens, 8 env hits — keywords: `energy`×2, `solarpunk`×2, `conservation`×1, `sustainability`×1, `waterhouse`×1, `air`×1
5. [https://trent.st/mojito/index.html](https://trent.st/mojito/index.html) — `en`, 343 tokens, 0 env hits
6. [https://trent.st/ffx/index.html](https://trent.st/ffx/index.html) — `en`, 290 tokens, 0 env hits
7. [https://trent.st/publications/index.html](https://trent.st/publications/index.html) — `en`, 2,574 tokens, 1 env hits — keywords: `natural`×1
8. [https://trent.st/tokenspice/index.html](https://trent.st/tokenspice/index.html) — `en`, 102 tokens, 0 env hits
9. [https://trent.st/content/20190531%20ai%20for%20good%20summit%20-%20workshop%20for%20ai%20commons%20afternoon%2025%20min%20-%20geneva.pptx](https://trent.st/content/20190531%20ai%20for%20good%20summit%20-%20workshop%20for%20ai%20commons%20afternoon%2025%20min%20-%20geneva.pptx) — `?`, 0 tokens, 0 env hits
10. [https://trent.st/content/20181004%20WorldSummitAI%20--%20Ocean%20Protocol%20new%20superpowers%20for%20data%20scientists.pptx](https://trent.st/content/20181004%20WorldSummitAI%20--%20Ocean%20Protocol%20new%20superpowers%20for%20data%20scientists.pptx) — `?`, 0 tokens, 0 env hits
11. [https://trent.st/content/2008-phd-abstract.txt](https://trent.st/content/2008-phd-abstract.txt) — `?`, 0 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `solarpunk` × 4
- `sustainability` × 3
- `energy` × 2
- `conservation` × 1
- `waterhouse` × 1
- `air` × 1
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
