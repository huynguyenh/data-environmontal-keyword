# Word Count Report: https://protagonist.co

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** el (primary: `el`)
- **translated:** 0
- **total_word_count:** 2,174
- **env_word_count:** 12
- **env_orientation_raw:** 0.55%

## Multi-language alternates declared by site

- `el` → [https://protagonist.co/](https://protagonist.co/)

## Sources cited (pages crawled)

1. [https://protagonist.co/](https://protagonist.co/) — `en`, 438 tokens, 3 env hits — keywords: `energy`×2, `air`×1
2. [https://protagonist.co/company/x-ai](https://protagonist.co/company/x-ai) — `en`, 164 tokens, 1 env hits — keywords: `natural`×1
3. [https://protagonist.co/company/telly](https://protagonist.co/company/telly) — `en`, 173 tokens, 0 env hits
4. [https://protagonist.co/company/epirus](https://protagonist.co/company/epirus) — `en`, 108 tokens, 2 env hits — keywords: `air`×1, `energy`×1
5. [https://protagonist.co/company/roam](https://protagonist.co/company/roam) — `en`, 157 tokens, 0 env hits
6. [https://protagonist.co/company/tenstorrent](https://protagonist.co/company/tenstorrent) — `en`, 364 tokens, 0 env hits
7. [https://protagonist.co/company/exowatt](https://protagonist.co/company/exowatt) — `en`, 166 tokens, 6 env hits — keywords: `energy`×5, `sustainable`×1
8. [https://protagonist.co/company/eluve](https://protagonist.co/company/eluve) — `en`, 190 tokens, 0 env hits
9. [https://protagonist.co/company/vivrelle](https://protagonist.co/company/vivrelle) — `en`, 99 tokens, 0 env hits
10. [https://protagonist.co/story](https://protagonist.co/story) — `en`, 242 tokens, 0 env hits
11. [https://protagonist.co/portfolio](https://protagonist.co/portfolio) — `en`, 20 tokens, 0 env hits
12. [https://protagonist.co/team](https://protagonist.co/team) — `?`, 0 tokens, 0 env hits
13. [https://protagonist.co/company](https://protagonist.co/company) — `?`, 0 tokens, 0 env hits
14. [https://protagonist.co/company/momentum](https://protagonist.co/company/momentum) — `en`, 21 tokens, 0 env hits
15. [https://protagonist.co/company/cleargrid](https://protagonist.co/company/cleargrid) — `en`, 32 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 8
- `air` × 2
- `natural` × 1
- `sustainable` × 1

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
