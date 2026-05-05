# Word Count Report: https://yolo.io

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 1,338
- **env_word_count:** 12
- **env_orientation_raw:** 0.90%

## Multi-language alternates declared by site

- `en` → [https://yolo.io/](https://yolo.io/)

## Sources cited (pages crawled)

1. [https://yolo.io/](https://yolo.io/) — `en`, 1,239 tokens, 12 env hits — keywords: `energy`×6, `carbon`×2, `natural`×2, `waterhouse`×2
2. [https://yolo.io/team](https://yolo.io/team) — `en`, 59 tokens, 0 env hits
3. [https://yolo.io/hello-world](https://yolo.io/hello-world) — `en`, 4 tokens, 0 env hits
4. [https://yolo.io/portfolio/alma](https://yolo.io/portfolio/alma) — `mixed`, 3 tokens, 0 env hits
5. [https://yolo.io/portfolio/alma-2](https://yolo.io/portfolio/alma-2) — `tl`, 3 tokens, 0 env hits
6. [https://yolo.io/portfolio/angkas](https://yolo.io/portfolio/angkas) — `mixed`, 3 tokens, 0 env hits
7. [https://yolo.io/portfolio/avatarux](https://yolo.io/portfolio/avatarux) — `en`, 3 tokens, 0 env hits
8. [https://yolo.io/portfolio/playdeck](https://yolo.io/portfolio/playdeck) — `en`, 3 tokens, 0 env hits
9. [https://yolo.io/portfolio/bombay](https://yolo.io/portfolio/bombay) — `en`, 3 tokens, 0 env hits
10. [https://yolo.io/portfolio/busha](https://yolo.io/portfolio/busha) — `mixed`, 3 tokens, 0 env hits
11. [https://yolo.io/portfolio/caleta](https://yolo.io/portfolio/caleta) — `en`, 3 tokens, 0 env hits
12. [https://yolo.io/portfolio/clever](https://yolo.io/portfolio/clever) — `it`, 3 tokens, 0 env hits
13. [https://yolo.io/portfolio/covalto](https://yolo.io/portfolio/covalto) — `en`, 3 tokens, 0 env hits
14. [https://yolo.io/portfolio/dabble-3](https://yolo.io/portfolio/dabble-3) — `en`, 3 tokens, 0 env hits
15. [https://yolo.io/portfolio/dabble](https://yolo.io/portfolio/dabble) — `en`, 3 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `carbon` × 2
- `natural` × 2
- `waterhouse` × 2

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
