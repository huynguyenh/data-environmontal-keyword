# Word Count Report: https://www.futurematters.capital

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 2,349
- **env_word_count:** 18
- **env_orientation_raw:** 0.77%

## Multi-language alternates declared by site

- `en` → [https://futurematters.capital/](https://futurematters.capital/)

## Sources cited (pages crawled)

1. [https://futurematters.capital/](https://futurematters.capital/) — `en`, 39 tokens, 1 env hits — keywords: `environment`×1
2. [https://futurematters.capital/about](https://futurematters.capital/about) — `en`, 171 tokens, 2 env hits — keywords: `climate`×1, `environmental`×1
3. [https://futurematters.capital/advisory](https://futurematters.capital/advisory) — `en`, 169 tokens, 0 env hits
4. [https://futurematters.capital/portfolio](https://futurematters.capital/portfolio) — `en`, 255 tokens, 2 env hits — keywords: `energy`×2
5. [https://futurematters.capital/team](https://futurematters.capital/team) — `en`, 54 tokens, 3 env hits — keywords: `sustainable`×2, `energy`×1
6. [https://futurematters.capital/focus](https://futurematters.capital/focus) — `en`, 216 tokens, 6 env hits — keywords: `energy`×3, `waste`×1, `environmental`×1, `sustainable`×1
7. [https://futurematters.capital/restructuring](https://futurematters.capital/restructuring) — `en`, 276 tokens, 1 env hits — keywords: `preserve`×1
8. [https://futurematters.capital/belorde](https://futurematters.capital/belorde) — `en`, 160 tokens, 3 env hits — keywords: `sustainable`×2, `sustainability`×1
9. [https://futurematters.capital/kapinos](https://futurematters.capital/kapinos) — `en`, 89 tokens, 0 env hits
10. [https://futurematters.capital/evaluation](https://futurematters.capital/evaluation) — `en`, 244 tokens, 0 env hits
11. [https://futurematters.capital/divestment](https://futurematters.capital/divestment) — `en`, 243 tokens, 0 env hits
12. [https://futurematters.capital/shulzhenko](https://futurematters.capital/shulzhenko) — `en`, 105 tokens, 0 env hits
13. [https://futurematters.capital/kamenskaya](https://futurematters.capital/kamenskaya) — `en`, 107 tokens, 0 env hits
14. [https://futurematters.capital/lavrov](https://futurematters.capital/lavrov) — `en`, 100 tokens, 0 env hits
15. [https://futurematters.capital/rembovsky](https://futurematters.capital/rembovsky) — `en`, 121 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `energy` × 6
- `sustainable` × 5
- `environmental` × 2
- `environment` × 1
- `climate` × 1
- `waste` × 1
- `preserve` × 1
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
