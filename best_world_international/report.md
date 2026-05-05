# Word Count Report: https://www.bestworld.com.sg

## Summary

- **crawl_status:** partial
- **pages_crawled:** 13
- **language_detected:** en
- **languages_available:** en (primary: `en`)
- **translated:** 0
- **total_word_count:** 6,181
- **env_word_count:** 40
- **env_orientation_raw:** 0.65%

## Multi-language alternates declared by site

- `en` → [https://bestworld.com.sg/](https://bestworld.com.sg/)

## Sources cited (pages crawled)

1. [https://bestworld.com.sg/](https://bestworld.com.sg/) — `en`, 463 tokens, 1 env hits — keywords: `sustainability`×1
2. [https://bestworld.com.sg/sustainability-reports](https://bestworld.com.sg/sustainability-reports) — `en`, 101 tokens, 3 env hits — keywords: `sustainability`×3
3. [https://bestworld.com.sg/zh-hans/sustainability-reports](https://bestworld.com.sg/zh-hans/sustainability-reports) — `mixed`, 193 tokens, 0 env hits
4. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2023](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2023) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
5. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2022](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2022) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
6. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2021](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2021) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
7. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2019](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2019) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
8. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2018](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2018) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
9. [https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2017](https://bestworld.com.sg/assets/flipbooks/sustainability-reports/2017) — `en`, 3 tokens, 1 env hits — keywords: `sustainability`×1
10. [https://bestworld.com.sg/who-we-are](https://bestworld.com.sg/who-we-are) — `en`, 2,155 tokens, 6 env hits — keywords: `environmental`×3, `sustainability`×1, `environments`×1, `waste`×1
11. [https://bestworld.com.sg/zh-hans](https://bestworld.com.sg/zh-hans) — `mixed`, 941 tokens, 0 env hits
12. [https://bestworld.com.sg/latest-news](https://bestworld.com.sg/latest-news) — `en`, 2,231 tokens, 23 env hits — keywords: `sustainability`×10, `environmental`×3, `sustainable`×2, `carbon`×2, `environment`×2, `solar`×2, `emissions`×1, `air`×1
13. [https://bestworld.com.sg/environmental-excellence](https://bestworld.com.sg/environmental-excellence) — `?`, 0 tokens, 0 env hits
14. [https://bestworld.com.sg/community-impact-volunteering](https://bestworld.com.sg/community-impact-volunteering) — `?`, 0 tokens, 0 env hits
15. [https://bestworld.com.sg/our-brands](https://bestworld.com.sg/our-brands) — `en`, 79 tokens, 1 env hits — keywords: `sustainability`×1

## Env-word breakdown (matched, in original language)

- `sustainability` × 22
- `environmental` × 6
- `sustainable` × 2
- `carbon` × 2
- `environment` × 2
- `solar` × 2
- `environments` × 1
- `waste` × 1
- `emissions` × 1
- `air` × 1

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
