# Word Count Report: https://www.enlightvc.com

## Summary

- **crawl_status:** partial
- **pages_crawled:** 14
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 12,129
- **env_word_count:** 76
- **env_orientation_raw:** 0.63%

## Multi-language alternates declared by site

- `en` → [https://en.enlightvc.com/](https://en.enlightvc.com/)

## Sources cited (pages crawled)

1. [https://en.enlightvc.com/](https://en.enlightvc.com/) — `en`, 1,574 tokens, 3 env hits — keywords: `water`×3
2. [https://en.enlightvc.com/esg](https://en.enlightvc.com/esg) — `en`, 1,370 tokens, 70 env hits — keywords: `climate`×18, `sustainability`×12, `energy`×10, `emissions`×6, `water`×6, `carbon`×4, `recycled`×4, `energy-efficient`×2, `waste`×2, `eco-friendly`×2, `purification`×2, `pollution`×2
3. [https://en.enlightvc.com/v1about](https://en.enlightvc.com/v1about) — `en`, 6,016 tokens, 0 env hits
4. [https://en.enlightvc.com/34](https://en.enlightvc.com/34) — `en`, 626 tokens, 0 env hits
5. [https://en.enlightvc.com/logout.cm?back_url=Lw%3D%3D](https://en.enlightvc.com/logout.cm?back_url=Lw%3D%3D) — `unknown`, 0 tokens, 0 env hits
6. [https://en.enlightvc.com/notice](https://en.enlightvc.com/notice) — `en`, 87 tokens, 0 env hits
7. [https://en.enlightvc.com/people](https://en.enlightvc.com/people) — `en`, 277 tokens, 0 env hits
8. [https://en.enlightvc.com/portfolio](https://en.enlightvc.com/portfolio) — `en`, 199 tokens, 0 env hits
9. [https://en.enlightvc.com/?redirect=no](https://en.enlightvc.com/?redirect=no) — `en`, 1,574 tokens, 3 env hits — keywords: `water`×3
10. [https://en.enlightvc.com/vision](https://en.enlightvc.com/vision) — `en`, 50 tokens, 0 env hits
11. [https://en.enlightvc.com/overview](https://en.enlightvc.com/overview) — `en`, 50 tokens, 0 env hits
12. [https://en.enlightvc.com/v1index](https://en.enlightvc.com/v1index) — `ko`, 146 tokens, 0 env hits
13. [https://en.enlightvc.com/about](https://en.enlightvc.com/about) — `?`, 0 tokens, 0 env hits
14. [https://en.enlightvc.com/v1contact](https://en.enlightvc.com/v1contact) — `en`, 110 tokens, 0 env hits
15. [https://en.enlightvc.com/v1fund](https://en.enlightvc.com/v1fund) — `en`, 50 tokens, 0 env hits

## Env-word breakdown (matched, in original language)

- `climate` × 18
- `water` × 12
- `sustainability` × 12
- `energy` × 10
- `emissions` × 6
- `carbon` × 4
- `recycled` × 4
- `energy-efficient` × 2
- `waste` × 2
- `eco-friendly` × 2
- `purification` × 2
- `pollution` × 2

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
