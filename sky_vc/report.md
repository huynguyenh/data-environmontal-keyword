# Word Count Report: https://www.sky-vc.com

## Summary

- **crawl_status:** success
- **pages_crawled:** 15
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 3,923
- **env_word_count:** 47
- **env_orientation_raw:** 1.20%

## Multi-language alternates declared by site

- `en` → [https://sky-vc.com/](https://sky-vc.com/)

## Sources cited (pages crawled)

1. [https://sky-vc.com/](https://sky-vc.com/) — `en`, 1,348 tokens, 8 env hits — keywords: `air`×3, `carbon`×2, `sustainable`×1, `energy`×1, `sustainability`×1
2. [https://sky-vc.com/about-us](https://sky-vc.com/about-us) — `en`, 599 tokens, 0 env hits
3. [https://sky-vc.com/platform](https://sky-vc.com/platform) — `en`, 206 tokens, 0 env hits
4. [https://sky-vc.com/portfolio-companies/airco](https://sky-vc.com/portfolio-companies/airco) — `en`, 166 tokens, 4 env hits — keywords: `carbon`×2, `sustainable`×1, `sustainability`×1
5. [https://sky-vc.com/portfolio-companies/clearjet](https://sky-vc.com/portfolio-companies/clearjet) — `en`, 133 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
6. [https://sky-vc.com/portfolio-companies/node](https://sky-vc.com/portfolio-companies/node) — `en`, 100 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
7. [https://sky-vc.com/portfolio-companies/aether-fuels](https://sky-vc.com/portfolio-companies/aether-fuels) — `en`, 162 tokens, 5 env hits — keywords: `carbon`×2, `emissions`×1, `sustainable`×1, `sustainability`×1
8. [https://sky-vc.com/portfolio-companies/tomorrow-io](https://sky-vc.com/portfolio-companies/tomorrow-io) — `en`, 160 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
9. [https://sky-vc.com/portfolio-companies/slice](https://sky-vc.com/portfolio-companies/slice) — `en`, 141 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
10. [https://sky-vc.com/portfolio-companies/turnkey](https://sky-vc.com/portfolio-companies/turnkey) — `en`, 132 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
11. [https://sky-vc.com/portfolio-companies/i6-group](https://sky-vc.com/portfolio-companies/i6-group) — `en`, 187 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
12. [https://sky-vc.com/portfolio-companies/blockapps](https://sky-vc.com/portfolio-companies/blockapps) — `en`, 115 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
13. [https://sky-vc.com/portfolio-companies/30secondstofly](https://sky-vc.com/portfolio-companies/30secondstofly) — `en`, 154 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
14. [https://sky-vc.com/portfolio-companies/wherobots](https://sky-vc.com/portfolio-companies/wherobots) — `en`, 148 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1
15. [https://sky-vc.com/portfolio-companies/nlx](https://sky-vc.com/portfolio-companies/nlx) — `en`, 172 tokens, 3 env hits — keywords: `carbon`×2, `sustainability`×1

## Env-word breakdown (matched, in original language)

- `carbon` × 26
- `sustainability` × 13
- `sustainable` × 3
- `air` × 3
- `energy` × 1
- `emissions` × 1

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
