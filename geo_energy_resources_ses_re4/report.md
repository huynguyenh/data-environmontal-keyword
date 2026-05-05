# Word Count Report: https://www.geocoal.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 4,507
- **env_word_count:** 25
- **env_orientation_raw:** 0.55%

## Multi-language alternates declared by site

- `en` → [https://geocoal.com/](https://geocoal.com/)

## Sources cited (pages crawled)

1. [https://geocoal.com/](https://geocoal.com/) — `en`, 109 tokens, 3 env hits — keywords: `energy`×2, `climate`×1
2. [https://geocoal.com/company-profile](https://geocoal.com/company-profile) — `en`, 256 tokens, 7 env hits — keywords: `energy`×5, `sustainable`×1, `environmental`×1
3. [https://geocoal.com/pttriaryani](https://geocoal.com/pttriaryani) — `en`, 337 tokens, 0 env hits
4. [https://geocoal.com/portfolio-assets](https://geocoal.com/portfolio-assets) — `en`, 204 tokens, 2 env hits — keywords: `eco-friendly`×1, `energy`×1
5. [https://geocoal.com/trans-maritim-pratama-bahari-segara-maritim](https://geocoal.com/trans-maritim-pratama-bahari-segara-maritim) — `en`, 199 tokens, 1 env hits — keywords: `energy`×1
6. [https://geocoal.com/internasional-prima-coal-49-owned](https://geocoal.com/internasional-prima-coal-49-owned) — `en`, 131 tokens, 0 env hits
7. [https://geocoal.com/marine-logistics](https://geocoal.com/marine-logistics) — `en`, 227 tokens, 2 env hits — keywords: `energy`×2
8. [https://geocoal.com/pttanah-bumbu-resources](https://geocoal.com/pttanah-bumbu-resources) — `en`, 326 tokens, 0 env hits
9. [https://geocoal.com/assets-portfolio](https://geocoal.com/assets-portfolio) — `en`, 204 tokens, 2 env hits — keywords: `eco-friendly`×1, `energy`×1
10. [https://geocoal.com/ptmarga-bara-jaya](https://geocoal.com/ptmarga-bara-jaya) — `en`, 176 tokens, 0 env hits
11. [https://geocoal.com/ptsungai-danau-jaya](https://geocoal.com/ptsungai-danau-jaya) — `en`, 334 tokens, 0 env hits
12. [https://geocoal.com/infrastructure](https://geocoal.com/infrastructure) — `en`, 150 tokens, 0 env hits
13. [https://geocoal.com/board-of-directors](https://geocoal.com/board-of-directors) — `en`, 682 tokens, 4 env hits — keywords: `natural`×1, `environment`×1, `environmental`×1, `sustainability`×1
14. [https://geocoal.com/coal-mining](https://geocoal.com/coal-mining) — `en`, 295 tokens, 0 env hits
15. [https://geocoal.com/key-management](https://geocoal.com/key-management) — `en`, 877 tokens, 4 env hits — keywords: `energy`×2, `natural`×2

## Env-word breakdown (matched, in original language)

- `energy` × 14
- `natural` × 3
- `environmental` × 2
- `eco-friendly` × 2
- `climate` × 1
- `sustainable` × 1
- `environment` × 1
- `sustainability` × 1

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
