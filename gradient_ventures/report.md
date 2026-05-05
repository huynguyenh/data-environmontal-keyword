# Word Count Report: https://www.gradient.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 11,880
- **env_word_count:** 13
- **env_orientation_raw:** 0.11%

## Multi-language alternates declared by site

- `en` → [https://gradient.com/](https://gradient.com/)

## Sources cited (pages crawled)

1. [https://gradient.com/](https://gradient.com/) — `en`, 231 tokens, 0 env hits
2. [https://gradient.com/news](https://gradient.com/news) — `en`, 6,580 tokens, 5 env hits — keywords: `air`×2, `sustainability`×1, `solar`×1, `natural`×1
3. [https://gradient.com/founders](https://gradient.com/founders) — `?`, 0 tokens, 0 env hits
4. [https://gradient.com/blog](https://gradient.com/blog) — `en`, 649 tokens, 1 env hits — keywords: `environments`×1
5. [https://gradient.com/team](https://gradient.com/team) — `en`, 55 tokens, 0 env hits
6. [https://gradient.com/portfolio](https://gradient.com/portfolio) — `en`, 2,480 tokens, 6 env hits — keywords: `energy`×2, `air`×1, `natural`×1, `environment`×1, `waste`×1
7. [https://gradient.com/team/andrew-brackin](https://gradient.com/team/andrew-brackin) — `en`, 185 tokens, 0 env hits
8. [https://gradient.com/team/darian-shirazi](https://gradient.com/team/darian-shirazi) — `en`, 205 tokens, 0 env hits
9. [https://gradient.com/team/zach-bratun-glennon](https://gradient.com/team/zach-bratun-glennon) — `en`, 353 tokens, 0 env hits
10. [https://gradient.com/team/clayton-petty](https://gradient.com/team/clayton-petty) — `en`, 185 tokens, 0 env hits
11. [https://gradient.com/team/denise-teng](https://gradient.com/team/denise-teng) — `en`, 235 tokens, 1 env hits — keywords: `environments`×1
12. [https://gradient.com/team/eylul-kayin](https://gradient.com/team/eylul-kayin) — `en`, 197 tokens, 0 env hits
13. [https://gradient.com/team/vig](https://gradient.com/team/vig) — `en`, 234 tokens, 0 env hits
14. [https://gradient.com/team/kyle-duffy](https://gradient.com/team/kyle-duffy) — `en`, 176 tokens, 0 env hits
15. [https://gradient.com/team/jackie-eicholz](https://gradient.com/team/jackie-eicholz) — `en`, 115 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `air` × 3
- `natural` × 2
- `environments` × 2
- `energy` × 2
- `sustainability` × 1
- `solar` × 1
- `environment` × 1
- `waste` × 1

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
