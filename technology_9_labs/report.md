# Word Count Report: https://t9l.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,286
- **env_word_count:** 8
- **env_orientation_raw:** 0.13%

## Multi-language alternates declared by site

- `en` → [https://t9l.com/](https://t9l.com/)

## Sources cited (pages crawled)

1. [https://t9l.com/](https://t9l.com/) — `en`, 2,328 tokens, 3 env hits — keywords: `air`×2, `sustainability`×1
2. [https://t9l.com/about](https://t9l.com/about) — `en`, 432 tokens, 2 env hits — keywords: `sustainable`×1, `sustainability`×1
3. [https://t9l.com/portfolio](https://t9l.com/portfolio) — `en`, 94 tokens, 1 env hits — keywords: `sustainability`×1
4. [https://t9l.com/submit-your-venture](https://t9l.com/submit-your-venture) — `en`, 343 tokens, 0 env hits
5. [https://t9l.com/partners](https://t9l.com/partners) — `en`, 41 tokens, 0 env hits
6. [https://t9l.com/team](https://t9l.com/team) — `en`, 537 tokens, 0 env hits
7. [https://t9l.com/media](https://t9l.com/media) — `en`, 196 tokens, 0 env hits
8. [https://t9l.com/www.linkedin.com/in/akajammythakkar](https://t9l.com/www.linkedin.com/in/akajammythakkar) — `?`, 0 tokens, 0 env hits
9. [https://t9l.com/portfolio/uolo](https://t9l.com/portfolio/uolo) — `en`, 296 tokens, 0 env hits
10. [https://t9l.com/portfolio/adda52](https://t9l.com/portfolio/adda52) — `en`, 238 tokens, 0 env hits
11. [https://t9l.com/portfolio/naptapgo](https://t9l.com/portfolio/naptapgo) — `en`, 383 tokens, 0 env hits
12. [https://t9l.com/portfolio/adeerapack](https://t9l.com/portfolio/adeerapack) — `en`, 335 tokens, 2 env hits — keywords: `sustainable`×2
13. [https://t9l.com/portfolio/peoplematters](https://t9l.com/portfolio/peoplematters) — `en`, 303 tokens, 0 env hits
14. [https://t9l.com/portfolio/healthtrip](https://t9l.com/portfolio/healthtrip) — `en`, 331 tokens, 0 env hits
15. [https://t9l.com/portfolio/docquity](https://t9l.com/portfolio/docquity) — `en`, 429 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `sustainability` × 3
- `sustainable` × 3
- `air` × 2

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
